#!/usr/bin/env python3
"""SSH ProxyCommand: tunnel SSH through the egress HTTP proxy.

Reads the proxy URL (including its auth) from the https_proxy / http_proxy
environment variable at runtime — NO credential is stored in this file.
Uses raw file descriptors (os.read/os.write) for stdin/stdout so there is
no buffering stall in the SSH handshake.
Usage: proxy-command.py <host> <port>
Intended for: ssh -o ProxyCommand="python3 proxy-command.py %h %p" ...
"""
import base64
import os
import socket
import sys
import threading
from urllib.parse import urlparse


def main():
    if len(sys.argv) < 3:
        sys.stderr.write("usage: proxy-command.py <host> <port>\n")
        return 1
    host, port = sys.argv[1], int(sys.argv[2])
    proxy_url = (os.environ.get("https_proxy") or os.environ.get("http_proxy")
                 or os.environ.get("HTTPS_PROXY") or os.environ.get("HTTP_PROXY"))
    if not proxy_url:
        sys.stderr.write("proxy-command: no proxy env var set\n")
        return 1
    p = urlparse(proxy_url)
    proxy_host, proxy_port = p.hostname, p.port or 3128
    auth = ""
    if p.username:
        creds = "%s:%s" % (p.username, p.password or "")
        auth = ("Proxy-Authorization: Basic %s\r\n"
                % base64.b64encode(creds.encode()).decode())
    try:
        s = socket.create_connection((proxy_host, proxy_port), timeout=20)
    except Exception as e:
        sys.stderr.write("proxy-command: cannot reach proxy: %s\n" % e)
        return 1
    req = ("CONNECT %s:%d HTTP/1.1\r\nHost: %s:%d\r\n%s\r\n"
           % (host, port, host, port, auth))
    try:
        s.sendall(req.encode())
    except Exception as e:
        sys.stderr.write("proxy-command: CONNECT send failed: %s\n" % e)
        return 1
    buf = b""
    try:
        while b"\r\n\r\n" not in buf:
            chunk = s.recv(4096)
            if not chunk:
                sys.stderr.write("proxy-command: proxy closed during CONNECT\n")
                return 1
            buf += chunk
    except Exception as e:
        sys.stderr.write("proxy-command: CONNECT read failed: %s\n" % e)
        return 1
    head, rest = buf.split(b"\r\n\r\n", 1)
    status = head.split(b"\r\n")[0].decode(errors="ignore")
    if " 200 " not in status:
        sys.stderr.write("proxy-command: CONNECT failed: %s\n" % status)
        return 1
    # Forward any bytes the proxy already delivered (e.g. the SSH banner),
    # then proxy stdin/stdout bidirectionally on raw fds.
    if rest:
        os.write(1, rest)

    def stdin_to_sock():
        try:
            while True:
                data = os.read(0, 16384)
                if not data:
                    break
                s.sendall(data)
        except Exception:
            pass
        finally:
            try:
                s.shutdown(socket.SHUT_WR)
            except Exception:
                pass

    def sock_to_stdout():
        try:
            while True:
                data = s.recv(16384)
                if not data:
                    break
                os.write(1, data)
        except Exception:
            pass

    t1 = threading.Thread(target=stdin_to_sock, daemon=True)
    t2 = threading.Thread(target=sock_to_stdout, daemon=True)
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    return 0


if __name__ == "__main__":
    sys.exit(main())
