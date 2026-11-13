#!/usr/bin/env python3
"""Minimal DNS stub for cloudflared on this VM.

BLOCKED (2026-11-12): UDP send is restricted in the sandbox — the stub binds
and receives queries but every sendto() fails with [Errno 1] Operation not
permitted. cloudflared has no edge-override flag and its proxy-dns option is
"no longer supported", so the DNS stub cannot make cloudflared work here.
Kept as a documented dead end. Do NOT retry this route without a sandbox
that allows UDP send. The working public link is the localhost.run tunnel
(see tools/live-view/tunnel/start-tunnel.sh).


Problem: the VM's system resolver returns "server misbehaving" for SRV
(and returns nothing for TXT) — cloudflared dies at edge discovery
(lookup _v2-origintunneld._tcp.argotunnel.com). Direct DNS to 1.1.1.1 is
blocked. But DoH via the egress proxy WORKS (curl to
https://cloudflare-dns.com/dns-query returns the SRV records).

This stub listens on UDP 127.0.0.1:53, answers every query by fetching
via DoH (curl, through the egress proxy), and returns a proper DNS
response packet. Run cloudflared with:
    --dns-resolver-addrs 127.0.0.1 --protocol http2

Stdlib only. No credentials in here. Cache is in-memory only.
"""
import json
import socket
import struct
import subprocess
import sys
import threading
import time

LISTEN_IP = "127.0.0.1"
LISTEN_PORT = 53
DOH_URL = "https://cloudflare-dns.com/dns-query"
CACHE_TTL_MIN = 30
CACHE_TTL_MAX = 300

cache = {}  # (qname_lower, qtype) -> (expire_ts, answers_list)
cache_lock = threading.Lock()

# qtype number -> DoH type string (DoH JSON API accepts numeric too)
TYPE_NAMES = {
    1: "A", 2: "NS", 5: "CNAME", 6: "SOA", 12: "PTR", 15: "MX",
    16: "TXT", 28: "AAAA", 33: "SRV", 65: "HTTPS",
}


def encode_name(name):
    """Encode a domain name as DNS labels. Returns bytes."""
    if name in (".", ""):
        return b"\x00"
    out = b""
    for label in name.rstrip(".").split("."):
        b = label.encode("utf-8", "ignore")
        out += bytes([len(b)]) + b
    return out + b"\x00"


def decode_name(msg, off):
    """Decode a (possibly compressed) domain name at offset off.
    Returns (name, next_offset)."""
    labels = []
    jumped = False
    next_off = off
    seen = set()
    while True:
        if off >= len(msg):
            break
        ln = msg[off]
        if ln == 0:
            if not jumped:
                next_off = off + 1
            break
        if ln & 0xC0 == 0xC0:
            if off + 1 >= len(msg):
                break
            ptr = ((ln & 0x3F) << 8) | msg[off + 1]
            if not jumped:
                next_off = off + 2
            jumped = True
            if ptr in seen:
                break
            seen.add(ptr)
            off = ptr
            continue
        labels.append(msg[off + 1:off + 1 + ln].decode("utf-8", "ignore"))
        off += 1 + ln
    return ".".join(labels), next_off


def doh_query(qname, qtype):
    """Fetch one record set via DoH JSON API (curl through the proxy).
    Returns (status, answers) where answers is a list of dicts
    {name, type, TTL, data}. Raises on transport failure."""
    key = (qname.lower(), qtype)
    now = time.time()
    with cache_lock:
        hit = cache.get(key)
        if hit and hit[0] > now:
            return hit[1], hit[2]
    url = "%s?name=%s&type=%d" % (DOH_URL, qname, qtype)
    out = subprocess.run(
        ["curl", "-s", "--max-time", "12", url,
         "-H", "Accept: application/dns-json"],
        capture_output=True, text=True, timeout=20)
    if out.returncode != 0 or not out.stdout.strip():
        raise RuntimeError("curl DoH failed rc=%d err=%s" % (
            out.returncode, (out.stderr or "")[:200]))
    j = json.loads(out.stdout)
    status = j.get("Status", 2)
    answers = j.get("Answer", []) or []
    # cache positive answers
    ttl = 60
    if answers:
        try:
            ttl = max(CACHE_TTL_MIN, min(CACHE_TTL_MAX, int(answers[0].get("TTL", 60))))
        except Exception:
            ttl = 60
    with cache_lock:
        cache[key] = (now + ttl, status, answers)
    return status, answers


def rdata_for(atype, data):
    """Convert a DoH JSON answer 'data' string to wire-format RDATA bytes."""
    if atype == 1:  # A
        return socket.inet_aton(data)
    if atype == 28:  # AAAA
        return socket.inet_pton(socket.AF_INET6, data)
    if atype in (2, 5):  # NS, CNAME
        return encode_name(data)
    if atype == 12:  # PTR
        return encode_name(data)
    if atype == 15:  # MX: "pref exchange"
        pref, exch = data.split(None, 1)
        return struct.pack("!H", int(pref)) + encode_name(exch)
    if atype == 16:  # TXT: data is one or more quoted strings
        out = b""
        s = data.strip()
        # split on quoted segments
        i = 0
        parts = []
        while i < len(s):
            if s[i] == '"':
                j = s.find('"', i + 1)
                if j < 0:
                    parts.append(s[i + 1:])
                    break
                parts.append(s[i + 1:j])
                i = j + 1
            else:
                i += 1
        if not parts:
            parts = [s]
        for p in parts:
            b = p.encode("utf-8", "ignore")
            out += bytes([len(b)]) + b
        return out
    if atype == 33:  # SRV: "priority weight port target"
        pri, weight, port, target = data.split(None, 3)
        return (struct.pack("!HHH", int(pri), int(weight), int(port))
                + encode_name(target))
    if atype == 6:  # SOA: "mname rname serial refresh retry expire minimum"
        f = data.split()
        out = encode_name(f[0]) + encode_name(f[1])
        for v in f[2:7]:
            out += struct.pack("!I", int(v))
        return out
    return None  # unsupported type


def build_response(query, qname, qtype, qclass):
    """Build a DNS response packet for one query. Returns bytes."""
    qid = query[0:2]
    # flags from query: copy RD bit, set QR + RA
    qflags = struct.unpack("!H", query[2:4])[0]
    rd = qflags & 0x0100
    # question section = bytes 12 .. end of question (re-parse to find end)
    try:
        _, qend = decode_name(query, 12)
        question = query[12:qend + 4]
    except Exception:
        question = query[12:]
    try:
        status, answers = doh_query(qname, qtype)
    except Exception as e:
        sys.stderr.write("DoH error %s %d: %s\n" % (qname, qtype, e))
        sys.stderr.flush()
        # SERVFAIL
        hdr = qid + struct.pack("!HHHHH", 0x8182, 1, 0, 0, 0)
        return hdr + question
    rcode = 0 if status == 0 else (3 if status == 3 else 2)
    an = b""
    count = 0
    for a in answers:
        atype = int(a.get("type", 0))
        if atype != qtype and not (qtype in (255,) and atype):
            # DoH sometimes returns CNAME chain alongside the asked type;
            # include CNAMEs too (they help the resolver), skip unrelated.
            if atype != 5:
                continue
        rdata = rdata_for(atype, str(a.get("data", "")))
        if rdata is None:
            continue
        ttl = int(a.get("TTL", 60))
        an += (b"\xc0\x0c" + struct.pack("!HHIH", atype, 1, ttl, len(rdata))
               + rdata)
        count += 1
    flags = 0x8000 | rd | 0x0080 | rcode  # QR + RD(copy) + RA + RCODE
    hdr = qid + struct.pack("!HHHHH", flags, 1, count, 0, 0)
    return hdr + question + an


def handle(data, addr, sock):
    try:
        if len(data) < 12:
            return
        qdcount = struct.unpack("!H", data[4:6])[0]
        if qdcount < 1:
            return
        qname, qoff = decode_name(data, 12)
        qtype, qclass = struct.unpack("!HH", data[qoff:qoff + 4])
        resp = build_response(data, qname, qtype, qclass)
        sock.sendto(resp, addr)
    except Exception as e:
        sys.stderr.write("handle error: %s\n" % e)
        sys.stderr.flush()


def main():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.bind((LISTEN_IP, LISTEN_PORT))
    sys.stderr.write("dns-stub listening UDP %s:%d\n" % (LISTEN_IP, LISTEN_PORT))
    sys.stderr.flush()
    while True:
        data, addr = sock.recvfrom(4096)
        t = threading.Thread(target=handle, args=(data, addr, sock), daemon=True)
        t.start()


if __name__ == "__main__":
    main()
