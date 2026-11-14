#!/usr/bin/env python3
"""sni-proxy.py — userspace SNI proxy that forces TLS clients through the
egress proxy, for tools that dial direct and die on the gateway's garbage.

Problem (proven 2026-11-14): the egress gateway intercepts ALL direct
outbound :443 and answers the TLS ClientHello with 5 bytes of non-TLS.
curl/Python work because they honor https_proxy. Go/Rust/Node tools
(zrok2's ziti SDK router dials, cloudflared, localtunnel, bore) dial
direct and die with "tls: first record does not look like a TLS handshake".

Fix: this proxy listens on 127.0.0.1:443. Router hostnames are pointed at
127.0.0.1 via an /etc/hosts override (bind-mounted inside a mount
namespace — see run-zrok-share-proxied.sh). For each inbound TLS
connection it:
  1. reads the ClientHello and extracts the SNI hostname,
  2. opens a TCP connection to the egress proxy (by IP, no DNS needed),
  3. sends CONNECT <sni>:443 with Proxy-Authorization taken from the
     https_proxy environment variable AT RUNTIME (never logged, never
     written to disk),
  4. on HTTP 200, forwards the buffered ClientHello bytes, then splices
     both directions. TLS passes through untouched, so the far end sees a
     normal TLS handshake with the correct SNI.

Stdlib only. No credentials in this file or its logs — logs carry only
timestamps, SNI hostnames, CONNECT status codes, and byte counts.
"""
import base64
import os
import socket
import struct
import sys
import threading
import time
import traceback
from urllib.parse import urlparse

LISTEN_IP = "127.0.0.1"
LISTEN_PORT = 443
# Egress proxy by IP (hatch-egress-proxy resolves to this; avoids DNS).
PROXY_IP = "198.19.0.1"
PROXY_PORT = 3128
LOG_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sni-proxy.log")
MAX_HELLO = 65536
CONNECT_TIMEOUT = 20
IDLE_TIMEOUT = 300

log_lock = threading.Lock()


def log(msg):
    line = "%s %s\n" % (time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()), msg)
    with log_lock:
        try:
            with open(LOG_PATH, "a") as f:
                f.write(line)
        except Exception:
            pass
    # NOTE: do NOT also write to stderr — the launcher redirects stderr to
    # this same log file, which would duplicate every line.


def proxy_auth_header():
    """Build Proxy-Authorization from the https_proxy env var at runtime.
    Returns '' if no credentials are present. The credential value is
    never logged or stored anywhere."""
    for var in ("https_proxy", "HTTPS_PROXY", "http_proxy", "HTTP_PROXY"):
        val = os.environ.get(var)
        if not val:
            continue
        try:
            p = urlparse(val)
        except Exception:
            continue
        if p.username and p.password:
            token = base64.b64encode(
                ("%s:%s" % (p.username, p.password)).encode("utf-8")
            ).decode("ascii")
            return "Proxy-Authorization: Basic %s\r\n" % token
        return ""
    return ""


def parse_sni(data):
    """Extract the SNI hostname from a (possibly partial) TLS ClientHello.
    Returns (hostname_or_None, need_more_bytes_bool)."""
    if len(data) < 5:
        return None, True
    # TLS record header: type(1) version(2) length(2)
    if data[0] != 0x16:  # not a handshake record
        return None, False
    rec_len = struct.unpack("!H", data[3:5])[0]
    if len(data) < 5 + rec_len:
        return None, True
    body = data[5:5 + rec_len]
    if len(body) < 4 or body[0] != 0x01:  # not ClientHello
        return None, False
    # handshake header: type(1) length(3); then version(2) random(32)
    off = 4 + 2 + 32
    if len(body) < off + 1:
        return None, False
    # session id
    sid_len = body[off]
    off += 1 + sid_len
    if len(body) < off + 2:
        return None, False
    # cipher suites
    cs_len = struct.unpack("!H", body[off:off + 2])[0]
    off += 2 + cs_len
    if len(body) < off + 1:
        return None, False
    # compression methods
    cm_len = body[off]
    off += 1 + cm_len
    if len(body) < off + 2:
        return None, False
    ext_total = struct.unpack("!H", body[off:off + 2])[0]
    off += 2
    end = min(len(body), off + ext_total)
    while off + 4 <= end:
        ext_type, ext_len = struct.unpack("!HH", body[off:off + 4])
        off += 4
        if off + ext_len > len(body):
            return None, True
        if ext_type == 0x0000:  # server_name
            ext = body[off:off + ext_len]
            if len(ext) < 2:
                return None, False
            list_len = struct.unpack("!H", ext[0:2])[0]
            p = 2
            while p + 3 <= 2 + list_len and p + 3 <= len(ext):
                name_type = ext[p]
                name_len = struct.unpack("!H", ext[p + 1:p + 3])[0]
                if name_type == 0:  # host_name
                    try:
                        return ext[p + 3:p + 3 + name_len].decode("ascii"), False
                    except Exception:
                        return None, False
                p += 3 + name_len
            return None, False
        off += ext_len
    return None, False


def splice(a, b, counter):
    """Copy bytes a -> b until EOF/error, then shut down b's write side."""
    try:
        while True:
            chunk = a.recv(65536)
            if not chunk:
                break
            counter[0] += len(chunk)
            b.sendall(chunk)
    except Exception:
        pass
    finally:
        try:
            b.shutdown(socket.SHUT_WR)
        except Exception:
            pass


def handle_client(client, addr):
    sni = None
    upstream = None
    try:
        client.settimeout(CONNECT_TIMEOUT)
        buf = b""
        sni = None
        need_more = True
        while need_more and len(buf) < MAX_HELLO:
            chunk = client.recv(16384)
            if not chunk:
                break
            buf += chunk
            sni, need_more = parse_sni(buf)
            if sni is None and not need_more:
                break
        if not sni:
            log("REJECT no-SNI from %s (first bytes: %s)" % (addr[0], buf[:8].hex()))
            return
        # CONNECT through the egress proxy.
        upstream = socket.create_connection((PROXY_IP, PROXY_PORT), timeout=CONNECT_TIMEOUT)
        req = (
            "CONNECT %s:443 HTTP/1.1\r\n"
            "Host: %s:443\r\n"
            "%s"
            "Proxy-Connection: keep-alive\r\n"
            "\r\n" % (sni, sni, proxy_auth_header())
        )
        upstream.sendall(req.encode("ascii"))
        resp = b""
        upstream.settimeout(CONNECT_TIMEOUT)
        while b"\r\n\r\n" not in resp and len(resp) < 8192:
            chunk = upstream.recv(4096)
            if not chunk:
                break
            resp += chunk
        status_line = resp.split(b"\r\n", 1)[0].decode("iso-8859-1", "replace")
        if " 200" not in status_line:
            log("CONNECT %s -> %s" % (sni, status_line))
            return
        # Success: forward the buffered ClientHello, then splice.
        upstream.sendall(buf)
        client.settimeout(IDLE_TIMEOUT)
        upstream.settimeout(IDLE_TIMEOUT)
        up_bytes = [0]
        down_bytes = [0]
        t1 = threading.Thread(target=splice, args=(client, upstream, up_bytes), daemon=True)
        t2 = threading.Thread(target=splice, args=(upstream, client, down_bytes), daemon=True)
        t1.start()
        t2.start()
        t1.join()
        t2.join()
        log("OK %s up=%d down=%d" % (sni, up_bytes[0], down_bytes[0]))
    except Exception as e:
        log("ERROR %s: %s" % (sni or addr, e))
    finally:
        for s in (client, upstream):
            if s is not None:
                try:
                    s.close()
                except Exception:
                    pass


def main():
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind((LISTEN_IP, LISTEN_PORT))
    srv.listen(128)
    log("sni-proxy listening %s:%d (egress %s:%d)" % (LISTEN_IP, LISTEN_PORT, PROXY_IP, PROXY_PORT))
    while True:
        try:
            client, addr = srv.accept()
        except Exception as e:
            log("accept error: %s" % e)
            time.sleep(0.2)
            continue
        threading.Thread(target=handle_client, args=(client, addr), daemon=True).start()


if __name__ == "__main__":
    main()
