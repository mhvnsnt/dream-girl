#!/usr/bin/env python3
"""Test whether an EXISTING WebSocket survives a localhost.run URL rotation.
Opens a WebSocket through the tunnel, does the RFB handshake, then keeps
sending FramebufferUpdateRequests while polling the public URL (curl) until
it goes 502 (rotated). Reports whether the WebSocket stays alive after the
rotation.
Usage: python3 test-ws-survives-rotation.py <subdomain> [max_wait_s]
"""
import sys, time, struct, subprocess
import websocket

SUB = sys.argv[1]
MAX_WAIT = float(sys.argv[2]) if len(sys.argv) > 2 else 600.0

_buf = b""

def recv_exact(ws, n, timeout=10):
    global _buf
    ws.settimeout(timeout)
    while len(_buf) < n:
        chunk = ws.recv()
        if isinstance(chunk, str):
            chunk = chunk.encode("latin-1")
        if not chunk:
            raise EOFError(f"closed after {len(_buf)}/{n} bytes")
        _buf += chunk
    out, _buf = _buf[:n], _buf[n:]
    return out

def url_status(sub):
    try:
        r = subprocess.run(
            ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}",
             "--max-time", "10", f"https://{sub}/vnc.html"],
            capture_output=True, text=True, timeout=15)
        return r.stdout.strip()
    except Exception as e:
        return f"curl-error:{e}"

url = f"wss://{SUB}/websockify"
print(f"opening WebSocket to {url} ...")
ws = websocket.create_connection(url, timeout=20)
print("websocket open")
ver = recv_exact(ws, 12)
ws.send(ver, opcode=websocket.ABNF.OPCODE_BINARY)
n = recv_exact(ws, 1)[0]
recv_exact(ws, n)
ws.send(struct.pack("B", 1), opcode=websocket.ABNF.OPCODE_BINARY)
res = struct.unpack(">I", recv_exact(ws, 4))[0]
assert res == 0
ws.send(struct.pack("B", 1), opcode=websocket.ABNF.OPCODE_BINARY)
init = recv_exact(ws, 24)
w, h = struct.unpack(">HH", init[0:4])
name_len = struct.unpack(">I", init[20:24])[0]
recv_exact(ws, name_len)
print(f"handshake done: {w}x{h}. Now polling the URL + pinging the WebSocket.")
print("If the WebSocket stays alive after the URL goes 502, the session survives rotation.")

t0 = time.time()
rotated_at = None
alive_after_rotation = None
while time.time() - t0 < MAX_WAIT:
    # 1. Poll the URL
    status = url_status(SUB)
    elapsed = time.time() - t0
    if status != "200" and rotated_at is None:
        rotated_at = elapsed
        print(f"[{elapsed:.0f}s] URL went {status} (ROTATED). Testing WebSocket...")
    # 2. Ping the WebSocket with a FramebufferUpdateRequest (incremental)
    try:
        ws.send(struct.pack(">BBHHHH", 3, 1, 0, 0, w, h),
                opcode=websocket.ABNF.OPCODE_BINARY)
        # Try to read a response (may be empty if nothing changed)
        ws.settimeout(3)
        try:
            msg = ws.recv()
            if isinstance(msg, str):
                msg = msg.encode("latin-1")
            # If we got a FramebufferUpdate (type 0), count it
            if msg and msg[0] == 0:
                print(f"[{elapsed:.0f}s] WebSocket ALIVE (got FramebufferUpdate, "
                      f"{len(msg)} bytes) — URL status {status}")
                if rotated_at is not None:
                    alive_after_rotation = elapsed - rotated_at
            else:
                print(f"[{elapsed:.0f}s] WebSocket responded (msg type {msg[0] if msg else 'empty'}) — URL {status}")
        except websocket.WebSocketTimeoutException:
            # No update (screen static) — that's fine, the socket is still open
            # if no exception was raised on send/recv.
            print(f"[{elapsed:.0f}s] WebSocket open, no update (screen static) — URL {status}")
            if rotated_at is not None and alive_after_rotation is None:
                alive_after_rotation = elapsed - rotated_at
    except Exception as e:
        print(f"[{elapsed:.0f}s] WebSocket FAILED: {type(e).__name__}: {e} — URL {status}")
        break
    if rotated_at is not None and alive_after_rotation is not None and alive_after_rotation > 30:
        print(f"RESULT: WebSocket survived {alive_after_rotation:.0f}s past rotation. "
              f"SESSION SURVIVES ROTATION.")
        break
    time.sleep(15)

if rotated_at is None:
    print(f"RESULT: URL never rotated within {MAX_WAIT:.0f}s (still 200). "
          f"WebSocket stayed alive the whole time.")
elif alive_after_rotation is None:
    print("RESULT: WebSocket DIED when the URL rotated. SESSION DOES NOT SURVIVE ROTATION.")
else:
    print(f"RESULT: WebSocket alive {alive_after_rotation:.0f}s after rotation.")
