#!/usr/bin/env python3
"""Test the WebSocket -> VNC path (what noVNC uses).
Connects to a websockify WebSocket endpoint and does the RFB handshake.
Usage: python3 test-websocket.py <ws_url> [timeout_s]
  ws_url: e.g. ws://localhost:6080/websockify
          or wss://<sub>.lhr.life/websockify
Prints each handshake step + timing, or the exact failure.
"""
import sys, time, struct
import websocket

URL = sys.argv[1]
TIMEOUT = float(sys.argv[2]) if len(sys.argv) > 2 else 20.0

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

t0 = time.time()
print(f"connecting to {URL} ...")
try:
    ws = websocket.create_connection(URL, timeout=TIMEOUT)
except Exception as e:
    print(f"CONNECT FAILED after {time.time()-t0:.1f}s: {type(e).__name__}: {e}")
    sys.exit(1)
print(f"websocket open in {time.time()-t0:.2f}s (status: connected)")

try:
    ver = recv_exact(ws, 12)
    print(f"RFB version: {ver!r} (+{time.time()-t0:.2f}s)")
    ws.send(ver, opcode=websocket.ABNF.OPCODE_BINARY)
    n = recv_exact(ws, 1)[0]
    types = recv_exact(ws, n)
    print(f"security types: {list(types)} (+{time.time()-t0:.2f}s)")
    assert 1 in types, "None auth not offered"
    ws.send(struct.pack("B", 1), opcode=websocket.ABNF.OPCODE_BINARY)
    res = struct.unpack(">I", recv_exact(ws, 4))[0]
    print(f"SecurityResult: {res} (+{time.time()-t0:.2f}s)")
    assert res == 0
    ws.send(struct.pack("B", 1), opcode=websocket.ABNF.OPCODE_BINARY)
    init = recv_exact(ws, 24)
    w, h = struct.unpack(">HH", init[0:4])
    name_len = struct.unpack(">I", init[20:24])[0]
    name = recv_exact(ws, name_len).decode("utf-8", "replace")
    print(f"ServerInit: {name} {w}x{h} (+{time.time()-t0:.2f}s)")
    print("WEBSOCKET -> VNC HANDSHAKE: SUCCESS")
except Exception as e:
    print(f"HANDSHAKE FAILED after {time.time()-t0:.1f}s: {type(e).__name__}: {e}")
    sys.exit(2)
finally:
    try:
        ws.close()
    except Exception:
        pass
