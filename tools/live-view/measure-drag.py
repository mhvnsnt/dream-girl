#!/usr/bin/env python3
"""Measure VNC frame rate during a real Blender viewport orbit.
Connects to the VNC server, dismisses the splash (Escape), then drags the
mouse in the 3D viewport to orbit the camera, counting incremental
framebuffer updates per second. Raw encoding (worst case).
Usage: python3 measure-drag.py [host] [port] [seconds]
"""
import socket, struct, sys, time, math

HOST = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 5910
DUR = float(sys.argv[3]) if len(sys.argv) > 3 else 10.0

def recvn(s, n):
    data = b""
    while len(data) < n:
        chunk = s.recv(n - len(data))
        if not chunk:
            raise EOFError(f"closed after {len(data)}/{n} bytes")
        data += chunk
    return data

def key(s, keysym, down):
    # KeyEvent: type 4, down flag, 2 padding, 4 keysym
    s.sendall(struct.pack(">BBHI", 4, 1 if down else 0, 0, keysym))

def pointer(s, x, y, buttons=0):
    # PointerEvent: type 5, button mask, x, y
    s.sendall(struct.pack(">BBHH", 5, buttons, x, y))

def fb_update_req(s, incremental, w, h):
    s.sendall(struct.pack(">BBHHHH", 3, 1 if incremental else 0, 0, 0, w, h))

s = socket.create_connection((HOST, PORT), timeout=15)
s.settimeout(15)
ver = recvn(s, 12)
s.sendall(ver)
n = recvn(s, 1)[0]
types = recvn(s, n)
s.sendall(struct.pack("B", 1))
res = struct.unpack(">I", recvn(s, 4))[0]
assert res == 0
s.sendall(struct.pack("B", 1))
init = recvn(s, 24)
w, h = struct.unpack(">HH", init[0:4])
bpp = init[4]
name_len = struct.unpack(">I", init[20:24])[0]
recvn(s, name_len)
print(f"server {w}x{h} bpp={bpp}")
s.sendall(struct.pack(">BBHI", 2, 0, 1, 0))  # Raw only

# Dismiss the splash with Escape (keysym 0xff1b)
key(s, 0xff1b, True)
key(s, 0xff1b, False)
time.sleep(1.0)
# Drain any pending framebuffer update from the splash dismiss
fb_update_req(s, False, w, h)
s.settimeout(2.0)
try:
    msg = recvn(s, 1)
    if msg[0] == 0:
        recvn(s, 1)
        nr = struct.unpack(">H", recvn(s, 2))[0]
        for _ in range(nr):
            rh = recvn(s, 12)
            rx, ry, rw, rhgt, enc = struct.unpack(">HHHHI", rh)
            recvn(s, rw * rhgt * (bpp // 8))
except (socket.timeout, EOFError):
    pass
s.settimeout(15)
print("splash dismissed, starting viewport drag...")

# Drag in the 3D viewport (centre-left area, away from the splash/toolbar).
# Middle-mouse drag orbits in Blender. Button mask bit 1 = middle (value 2).
# We move the mouse in a slow circle while holding middle button.
cx, cy = 500, 400
updates = 0
bytes_in = 0
rects = 0
t_start = time.time()
t_end = t_start + DUR
i = 0
pointer(s, cx, cy, 0)
time.sleep(0.2)
pointer(s, cx, cy, 2)  # middle button down
while time.time() < t_end:
    ang = (i % 72) * 5 * math.pi / 180
    mx = int(cx + 150 * math.cos(ang))
    my = int(cy + 150 * math.sin(ang))
    pointer(s, mx, my, 2)
    fb_update_req(s, True, w, h)
    s.settimeout(0.5)
    try:
        msg = recvn(s, 1)
        if msg[0] == 0:
            recvn(s, 1)
            nr = struct.unpack(">H", recvn(s, 2))[0]
            updates += 1
            rects += nr
            for _ in range(nr):
                rh = recvn(s, 12)
                rx, ry, rw, rhgt, enc = struct.unpack(">HHHHI", rh)
                nb = rw * rhgt * (bpp // 8)
                recvn(s, nb)
                bytes_in += nb
    except (socket.timeout, EOFError):
        pass
    s.settimeout(15)
    i += 1
    time.sleep(0.02)
pointer(s, cx, cy, 0)  # release
elapsed = time.time() - t_start
print(f"viewport drag: {updates} updates in {elapsed:.1f}s = "
      f"{updates / elapsed:.1f} updates/sec, {rects} rects, "
      f"{bytes_in / elapsed / 1024:.0f} KB/s ({i} pointer moves)")
print("NOTE: Raw encoding is the worst case. Tight/ZRLE (what noVNC uses) "
      "compresses far better, so the real noVNC frame rate is higher.")
