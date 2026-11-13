#!/usr/bin/env python3
"""Measure VNC (RFB) latency + frame rate on the live-view display :10.
Minimal RFB client: handshake, Raw encoding, full-frame timing, then
incremental-update rate while the mouse moves (a proxy for UI responsiveness).
Usage: python3 measure-vnc.py [host] [port] [seconds]
Prints: full-frame transfer time (ms), incremental updates/sec, bytes/sec.
No decoding of Tight/ZRLE - Raw only, so the numbers are the worst case.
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

s = socket.create_connection((HOST, PORT), timeout=15)
s.settimeout(15)
ver = recvn(s, 12)
s.sendall(ver)
n = recvn(s, 1)[0]
types = recvn(s, n)
assert 1 in types, f"None auth not offered: {list(types)}"
s.sendall(struct.pack("B", 1))
res = struct.unpack(">I", recvn(s, 4))[0]
assert res == 0, f"SecurityResult {res}"
s.sendall(struct.pack("B", 1))
init = recvn(s, 24)
w, h = struct.unpack(">HH", init[0:4])
bpp = init[4]
name_len = struct.unpack(">I", init[20:24])[0]
name = recvn(s, name_len).decode("utf-8", "replace")
print(f"server: {name} {w}x{h} bpp={bpp}")
s.sendall(struct.pack(">BBHI", 2, 0, 1, 0))
t0 = time.time()
s.sendall(struct.pack(">BBHHHH", 3, 0, 0, 0, w, h))
msg = recvn(s, 1)
assert msg[0] == 0, f"expected FramebufferUpdate, got {msg[0]}"
recvn(s, 1)
nrects = struct.unpack(">H", recvn(s, 2))[0]
total_bytes = 0
for _ in range(nrects):
    rh = recvn(s, 12)
    rx, ry, rw, rhgt, enc = struct.unpack(">HHHHI", rh)
    assert enc == 0, f"expected Raw encoding, got {enc}"
    nbytes = rw * rhgt * (bpp // 8)
    recvn(s, nbytes)
    total_bytes += nbytes
t_full = time.time()
full_ms = (t_full - t0) * 1000
print(f"full frame: {nrects} rects, {total_bytes} bytes, {full_ms:.0f} ms "
      f"({total_bytes / max(t_full - t0, 1e-9) / 1e6:.1f} MB/s)")
updates = 0
bytes_in = 0
t_start = time.time()
t_end = t_start + DUR
i = 0
while time.time() < t_end:
    ang = (i % 36) * 10 * math.pi / 180
    mx = int(w / 2 + 200 * math.cos(ang))
    my = int(h / 2 + 200 * math.sin(ang))
    s.sendall(struct.pack(">BBHH", 5, 0, mx, my))
    s.sendall(struct.pack(">BBHHHH", 3, 1, 0, 0, w, h))
    s.settimeout(0.5)
    try:
        msg = recvn(s, 1)
        if msg[0] == 0:
            recvn(s, 1)
            nr = struct.unpack(">H", recvn(s, 2))[0]
            updates += 1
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
    time.sleep(0.05)
elapsed = time.time() - t_start
print(f"incremental: {updates} updates in {elapsed:.1f}s = "
      f"{updates / elapsed:.1f} updates/sec, {bytes_in / elapsed / 1024:.0f} KB/s "
      f"({i} pointer moves sent)")
print("NOTE: Raw encoding is the worst case. Tight/ZRLE (what noVNC uses) "
      "compresses far better, so the real noVNC frame rate is higher.")
