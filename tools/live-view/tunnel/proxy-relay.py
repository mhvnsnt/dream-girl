#!/usr/bin/env python3
"""TCP relay through the egress HTTP proxy (CONNECT method).

Listens on a local port and forwards each connection to a target host:port
via an HTTP CONNECT tunnel through the egress proxy. Lets tools that have
no proxy support (e.g. bore, which needs a raw TCP connection to
bore.pub:7835) reach the internet through this VM's egress proxy.

The proxy URL (including its auth) is read from the https_proxy / http_proxy
env var at runtime — NO credential is stored in this file or on the
command line.

Usage:
    python3 proxy-relay.py <listen_port> <target_host> <target_port>
Example (bore):
    python3 proxy-relay.py 17835 bore.pub 7835 &
    bore local 6080 --to localhost:17835
"""
import os
import socket
import sys
import threading
from urllib.parse import urlparse

def get_proxy():
    url = os.environ.get("https_proxy") or os.environ.get("http_proxy")
    if not url:
        raise RuntimeError("no https_proxy/http_proxy env var set")
    return urlparse(url)

def connect_via_proxy(proxy, target_host, target_port):
    """Open a CONNECT tunnel to target through the proxy. Returns a socket."""
    s = socket.create_connection((proxy.hostname, proxy.port or 3128), timeout=20)
    auth = ""
    if proxy.username:
        import base64
        creds = "%s:%s" % (proxy.username, proxy.password or "")
        auth = "Proxy-Authorization: Basic %s\r\n" % base64.b64encode(creds.encode()).decode()
    req = ("CONNECT %s:%d HTTP/1.1\r\nHost: %s:%d\r\n%s\r\n" % (
        target_host, target_port, target_host, target_port, auth)).encode()
    s.sendall(req)
    # Read the proxy response headers.
    buf = b""
    while b"\r\n\r\n" not in buf:
        chunk = s.recv(4096)
        if not chunk:
            raise RuntimeError("proxy closed the connection during CONNECT")
        buf += chunk
    status = buf.split(b"\r\n", 1)[0].decode(errors="replace")
    if " 200" not in status:
        raise RuntimeError("proxy CONNECT failed: %s" % status)
    return s

def relay(a, b):
    try:
        while True:
            data = a.recv(65536)
            if not data:
                break
            b.sendall(data)
    except OSError:
        pass
    finally:
        try: a.shutdown(socket.SHUT_RD)
        except OSError: pass
        try: b.shutdown(socket.SHUT_WR)
        except OSError: pass

def handle(client, proxy, target_host, target_port):
    try:
        upstream = connect_via_proxy(proxy, target_host, target_port)
    except Exception as e:
        print("relay: CONNECT to %s:%d failed: %s" % (target_host, target_port, e), flush=True)
        client.close()
        return
    t1 = threading.Thread(target=relay, args=(client, upstream), daemon=True)
    t2 = threading.Thread(target=relay, args=(upstream, client), daemon=True)
    t1.start(); t2.start()
    t1.join(); t2.join()
    client.close(); upstream.close()

def main():
    if len(sys.argv) != 4:
        print(__doc__)
        sys.exit(1)
    listen_port = int(sys.argv[1])
    target_host = sys.argv[2]
    target_port = int(sys.argv[3])
    proxy = get_proxy()
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind(("127.0.0.1", listen_port))
    srv.listen(16)
    print("relay: 127.0.0.1:%d -> %s:%d via %s:%d" % (
        listen_port, target_host, target_port, proxy.hostname, proxy.port or 3128), flush=True)
    while True:
        client, _ = srv.accept()
        threading.Thread(target=handle, args=(client, proxy, target_host, target_port), daemon=True).start()

if __name__ == "__main__":
    main()
