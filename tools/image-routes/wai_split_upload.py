#!/usr/bin/env python3
"""Stream the WAI-NSFW-illustrious-SDXL weights (v14.0) from HuggingFace into
the dream-girl repo in 10 MB split pieces -- WITHOUT storing the whole model locally.

Source (verified 2026-11-15, not guessed):
  HuggingFace repo : mirroring/horde_models
  File             : waiNSFWIllustrious_v140.safetensors
  URL              : https://huggingface.co/mirroring/horde_models/resolve/main/waiNSFWIllustrious_v140.safetensors
  Size             : 6,938,040,682 bytes (matches the route-switch lane's local copy exactly)
  SHA-256          : BDB59BAC77D94AE7A55FF893170F9554C3F349E48A1B73C0C17C0B7C6F4D41A2
                     (from the AI Horde model reference -- the authoritative record for
                     the model Horde serves; reassembly verifies against it)
  Horde model name : WAI-NSFW-illustrious-SDXL, version 14.0
  Civitai homepage : https://civitai.com/models/827184?modelVersionId=1761560

Method:
  - Each 10 MB chunk is fetched from HuggingFace with an HTTP Range request
    (only that chunk is ever in memory -- the full 7 GB model is never stored
    locally, and no chunk file is ever written to disk).
  - Each chunk is uploaded as a GitHub git-data API blob (base64), and the
    blob SHA is verified against the locally computed git blob SHA.
  - Progress is recorded in a state JSON after every chunk, so a re-run
    resumes from the last uploaded chunk (no re-upload).
  - When all chunks are uploaded, a MANIFEST.json is built (chunk list +
    per-chunk SHA-256 + blob SHA + full-model SHA), a tree is created on the
    current main HEAD, a commit is made, and the main ref is patched.
    The tree/commit step re-reads the current main HEAD at finalize time,
    so it is safe even if main moved while the upload was running.
  - On a GitHub 403 (rate limit) or a repeated network failure the script
    stops cleanly, saves state, and exits -- re-run it to resume. It never
    hammers the API.

Usage:
  python3 tools/image-routes/wai_split_upload.py [--limit N] [--finalize-only] [--dry-run]
  python3 tools/image-routes/wai_split_upload.py --limit 1   # test: first chunk only
"""

import argparse
import base64
import hashlib
import json
import os
import subprocess
import sys
import time
import urllib.request


class _ResilientWriter:
    """stdout/stderr wrapper: the home quota wall makes log writes fail
    intermittently with EPERM, and an uncaught print error would kill the
    whole upload run. State (not the log) is the source of truth, so a
    failed print is swallowed instead of crashing the run."""

    def __init__(self, stream):
        self._stream = stream

    def write(self, s):
        try:
            return self._stream.write(s)
        except OSError:
            return len(s)

    def flush(self):
        try:
            self._stream.flush()
        except OSError:
            pass

    def __getattr__(self, name):
        return getattr(self._stream, name)


sys.stdout = _ResilientWriter(sys.stdout)
sys.stderr = _ResilientWriter(sys.stderr)

# --- Source (verified 2026-11-15, not guessed) ---
HF_REPO = "mirroring/horde_models"
HF_FILE = "waiNSFWIllustrious_v140.safetensors"
HF_URL = f"https://huggingface.co/{HF_REPO}/resolve/main/{HF_FILE}"
MODEL_SIZE = 6938040682
MODEL_SHA256 = "BDB59BAC77D94AE7A55FF893170F9554C3F349E48A1B73C0C17C0B7C6F4D41A2"
MODEL_NAME = "WAI-NSFW-illustrious-SDXL"
MODEL_VERSION = "14.0"
HORDE_MODEL = "WAI-NSFW-illustrious-SDXL"
CIVITAI_URL = "https://civitai.com/models/827184?modelVersionId=1761560"

CHUNK_SIZE = 10_000_000  # 10 MB, the Batch 14 precedent
CHUNK_COUNT = (MODEL_SIZE + CHUNK_SIZE - 1) // CHUNK_SIZE  # 694
CHUNK_DIR = "models/wai-nsfw-illustrious-sdxl"
REPO = "mhvnsnt/dream-girl"

WORKDIR = os.path.expanduser("~/workspace/wai-split-work")
STATE_PATH = os.path.join(WORKDIR, "upload_state.json")
REPO_ROOT = os.path.expanduser("~/workspace/dream-girl-fresh")


def chunk_name(i):
    return f"part-{i + 1:04d}.safetensors"


def chunk_range(i):
    start = i * CHUNK_SIZE
    end = min(start + CHUNK_SIZE, MODEL_SIZE) - 1
    return start, end


def chunk_size(i):
    start, end = chunk_range(i)
    return end - start + 1


def git_blob_sha(data):
    h = hashlib.sha1()
    h.update(b"blob %d\0" % len(data))
    h.update(data)
    return h.hexdigest()


def run_gh(args, input_bytes=None, timeout=600):
    cmd = ["gh", "api"] + args
    p = subprocess.run(cmd, input=input_bytes, capture_output=True, timeout=timeout)
    return p.returncode, p.stdout.decode("utf-8", "replace"), p.stderr.decode("utf-8", "replace")


def gh_json(args, input_bytes=None, timeout=600, tries=3):
    # GitHub's API is flaky tonight (502s, 401 bursts, unexpected EOFs).
    # Retry transient failures; a 403 / rate-limit is a hard stop, never retried.
    last_err = None
    for attempt in range(1, tries + 1):
        rc, out, err = run_gh(args, input_bytes=input_bytes, timeout=timeout)
        if rc == 0:
            if not out.strip():
                return {}
            try:
                return json.loads(out)
            except json.JSONDecodeError:
                # gh --jq returns raw strings (unquoted, e.g. a bare commit SHA);
                # json.loads chokes on those ("Extra data"), so treat raw text as the value.
                return out.strip()
        last_err = f"gh api {' '.join(args)} failed (rc={rc}): {err.strip()[:500]}"
        if "403" in err or "rate limit" in err.lower():
            break
        print(f"  gh api attempt {attempt} failed ({last_err[:200]}); retrying...",
              flush=True)
        if attempt < tries:
            time.sleep(15 * (2 ** (attempt - 1)))
    raise RuntimeError(last_err)


def rate_limit_remaining():
    d = gh_json(["rate_limit", "--jq", ".resources.core.remaining"])
    if isinstance(d, int):
        return d
    if isinstance(d, str):
        return int(d)
    return int(d.get("remaining", 0))


def download_chunk(i, tries=4):
    """Download one 10 MB chunk from HuggingFace via an HTTP Range request.

    Uses curl (not urllib): curl is proven to fetch a 10 MB Range in ~31 s
    on this VM, while urllib's reads stall and hit the 180 s timeout on the
    same ranges. The bytes come back on curl's stdout -- only that chunk is
    ever in memory, and no chunk file is ever written to disk.
    """
    start, end = chunk_range(i)
    want = end - start + 1
    last_err = None
    for attempt in range(1, tries + 1):
        try:
            p = subprocess.run(
                ["curl", "-sL", "--max-time", "300",
                 "-r", f"{start}-{end}", HF_URL],
                capture_output=True, timeout=330)
            if p.returncode != 0:
                raise RuntimeError(f"curl rc={p.returncode}: "
                                   f"{p.stderr.decode('utf-8', 'replace')[:200]}")
            data = p.stdout
            if len(data) != want:
                raise RuntimeError(f"chunk {i + 1}: got {len(data)} bytes, want {want}")
            return data
        except Exception as e:
            last_err = e
            print(f"  chunk {i + 1} download attempt {attempt} failed: {e}", flush=True)
            if attempt < tries:
                time.sleep(10 * (2 ** (attempt - 1)))
    raise RuntimeError(f"chunk {i + 1}: download failed after {tries} attempts: {last_err}")


def upload_blob(data, tries=5):
    """Create a GitHub blob for one chunk, retrying transient failures.

    The blob POST intermittently returns 401 Bad credentials even though the
    token is valid (observed 2026-11-15: some large blob POSTs fail while
    others succeed on the same token at the same time, and the failures come
    in bursts that last a few minutes). Retrying after a longer wait usually
    succeeds. Retries are safe: blobs are content-addressed, so re-uploading
    the same bytes returns the same blob SHA.
    """
    b64 = base64.b64encode(data).decode()
    payload = json.dumps({"content": b64, "encoding": "base64"}).encode()
    expected = git_blob_sha(data)
    last_err = None
    for attempt in range(1, tries + 1):
        try:
            d = gh_json([f"repos/{REPO}/git/blobs", "--input", "-"],
                        input_bytes=payload, timeout=600)
            sha = d.get("sha")
            if sha != expected:
                raise RuntimeError(f"blob SHA mismatch: API returned {sha}, "
                                   f"expected {expected}")
            return sha
        except Exception as e:
            last_err = e
            print(f"  blob upload attempt {attempt} failed: {str(e)[:200]}", flush=True)
            if attempt < tries:
                wait = 15 * (2 ** (attempt - 1))
                print(f"  waiting {wait}s before retry...", flush=True)
                time.sleep(wait)
    raise RuntimeError(f"blob upload failed after {tries} attempts: {last_err}")


def load_state(state_path=STATE_PATH):
    if os.path.exists(state_path):
        with open(state_path) as f:
            return json.load(f)
    return {"chunks": {}}


def save_state(state, state_path=STATE_PATH):
    # The home quota wall makes small writes fail intermittently with EPERM
    # (Errno 1); a failed save used to crash the whole shard run and lose
    # the just-uploaded chunk's record. Retry the atomic write for up to
    # ~5 min -- writes land in a good window far sooner than that.
    os.makedirs(os.path.dirname(state_path) or ".", exist_ok=True)
    tmp = state_path + ".tmp"
    last_err = None
    for attempt in range(1, 61):
        try:
            with open(tmp, "w") as f:
                json.dump(state, f, indent=2)
            os.replace(tmp, state_path)
            return
        except OSError as e:
            last_err = e
            print(f"  save_state attempt {attempt} failed ({e}); retrying...",
                  flush=True)
            time.sleep(5)
    raise last_err


def build_manifest(state):
    chunks = []
    for i in range(CHUNK_COUNT):
        rec = state["chunks"].get(str(i))
        start, end = chunk_range(i)
        chunks.append({
            "index": i + 1,
            "file": f"{CHUNK_DIR}/{chunk_name(i)}",
            "byte_range": [start, end],
            "size": chunk_size(i),
            "sha256": rec["sha256"] if rec else None,
            "blob_sha": rec["blob_sha"] if rec else None,
        })
    return {
        "model": MODEL_NAME,
        "version": MODEL_VERSION,
        "horde_model": HORDE_MODEL,
        "source": {
            "huggingface_repo": HF_REPO,
            "file": HF_FILE,
            "url": HF_URL,
            "civitai": CIVITAI_URL,
        },
        "size_bytes": MODEL_SIZE,
        "sha256": MODEL_SHA256,
        "chunk_size_bytes": CHUNK_SIZE,
        "chunk_count": CHUNK_COUNT,
        "chunks": chunks,
        "notes": ("Weights are split into 10 MB pieces (GitHub rejects any single file over "
                  "100 MB). Reassemble with tools/image-routes/wai_reassemble.py. "
                  "Private use only -- never into a public repo."),
    }


def finalize(state):
    # Re-read current main HEAD at finalize time (main may have moved during the upload).
    head = gh_json([f"repos/{REPO}/git/refs/heads/main", "--jq", ".object.sha"])
    head_sha = head if isinstance(head, str) else head.get("sha")
    commit = gh_json([f"repos/{REPO}/git/commits/{head_sha}", "--jq", ".tree.sha"])
    base_tree = commit if isinstance(commit, str) else commit.get("sha")
    print(f"finalize: base main {head_sha}, base tree {base_tree}", flush=True)
    # Build the manifest (complete) and write it to disk.
    manifest = build_manifest(state)
    missing = [c["index"] for c in manifest["chunks"] if not c["blob_sha"]]
    if missing:
        raise RuntimeError(f"finalize: {len(missing)} chunks missing blob SHAs: {missing[:10]}")
    manifest_path = os.path.join(REPO_ROOT, CHUNK_DIR, "MANIFEST.json")
    os.makedirs(os.path.dirname(manifest_path), exist_ok=True)
    with open(manifest_path, "w") as f:
        json.dump(manifest, f, indent=2)
    # Tree building: GitHub's git/trees API 502s on a ~694-entry tree (verified
    # 2026-11-16: 1-entry and 100-entry trees OK, 694-entry 502s with and
    # without a base_tree). So the models/wai-nsfw-illustrious-sdxl/ directory
    # tree is built incrementally in batches of 100 (base_tree chaining),
    # then attached to the root tree as a single tree entry. Paths stay flat:
    # part-NNNN files directly in the directory, exactly as the manifest lists.
    def upload_text_blob(path):
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        payload = json.dumps({"content": content, "encoding": "utf-8"}).encode()
        d = gh_json([f"repos/{REPO}/git/blobs", "--input", "-"],
                    input_bytes=payload, timeout=300)
        return d["sha"]

    readme_sha = upload_text_blob(os.path.join(REPO_ROOT, f"{CHUNK_DIR}/README.md"))
    manifest_sha = upload_text_blob(manifest_path)
    print(f"finalize: README blob {readme_sha}, MANIFEST blob {manifest_sha}", flush=True)
    dir_entries = []
    for i in range(CHUNK_COUNT):
        rec = state["chunks"][str(i)]
        dir_entries.append({"path": chunk_name(i), "mode": "100644",
                            "type": "blob", "sha": rec["blob_sha"]})
    dir_entries.append({"path": "README.md", "mode": "100644",
                        "type": "blob", "sha": readme_sha})
    dir_entries.append({"path": "MANIFEST.json", "mode": "100644",
                        "type": "blob", "sha": manifest_sha})
    dir_tree_sha = None
    BATCH = 100
    for start in range(0, len(dir_entries), BATCH):
        batch = dir_entries[start:start + BATCH]
        payload = {"tree": batch}
        if dir_tree_sha is not None:
            payload["base_tree"] = dir_tree_sha
        tree = gh_json([f"repos/{REPO}/git/trees", "--input", "-"],
                       input_bytes=json.dumps(payload).encode(), timeout=600)
        dir_tree_sha = tree["sha"]
        print(f"finalize: dir tree batch {start // BATCH + 1} -> {dir_tree_sha} "
              f"({min(start + BATCH, len(dir_entries))}/{len(dir_entries)} entries)",
              flush=True)
    # Verify the directory tree holds exactly the 694 chunks + README + MANIFEST.
    dir_check = gh_json([f"repos/{REPO}/git/trees/{dir_tree_sha}"])
    dir_paths = {e["path"] for e in dir_check["tree"]}
    expect = {chunk_name(i) for i in range(CHUNK_COUNT)} | {"README.md", "MANIFEST.json"}
    if dir_paths != expect:
        raise RuntimeError(f"finalize: dir tree mismatch -- have {len(dir_paths)} entries, "
                           f"missing {sorted(expect - dir_paths)[:5]}, "
                           f"extra {sorted(dir_paths - expect)[:5]}")
    print(f"finalize: dir tree verified ({len(dir_paths)} entries)", flush=True)
    # Root tree: the directory tree as one entry + the two tool scripts inline.
    entries = [{"path": CHUNK_DIR, "mode": "040000", "type": "tree", "sha": dir_tree_sha}]
    for rel in ["tools/image-routes/wai_split_upload.py",
                "tools/image-routes/wai_reassemble.py"]:
        p = os.path.join(REPO_ROOT, rel)
        with open(p, "r", encoding="utf-8") as f:
            content = f.read()
        entries.append({"path": rel, "mode": "100644", "type": "blob", "content": content})
    tree_payload = json.dumps({"base_tree": base_tree, "tree": entries}).encode()
    tree = gh_json([f"repos/{REPO}/git/trees", "--input", "-"],
                   input_bytes=tree_payload, timeout=600)
    tree_sha = tree["sha"]
    print(f"finalize: tree {tree_sha} ({len(entries)} root entries, dir tree {dir_tree_sha})", flush=True)
    # Verify the root tree did not drop the existing models/ siblings: the new
    # models/ subtree must contain every base models/ entry plus the new dir.
    def _tree_entries(sha):
        return {e["path"]: e for e in gh_json([f"repos/{REPO}/git/trees/{sha}"])["tree"]}
    base_root = _tree_entries(base_tree)
    new_root = _tree_entries(tree_sha)
    if "models" in base_root:
        base_models = _tree_entries(base_root["models"]["sha"])
        new_models = _tree_entries(new_root["models"]["sha"])
        lost = set(base_models) - set(new_models)
        if lost:
            raise RuntimeError(f"finalize: root tree would drop models/ entries: {sorted(lost)}")
        if "wai-nsfw-illustrious-sdxl" not in new_models:
            raise RuntimeError("finalize: new dir missing from models/ in root tree")
    print("finalize: root tree verified (models/ siblings preserved)", flush=True)
    commit_payload = json.dumps({
        "message": "Land WAI-NSFW-illustrious-SDXL v14.0 weights in 10 MB split pieces + split/reassemble scripts",
        "tree": tree_sha, "parents": [head_sha]}).encode()
    new_commit = gh_json([f"repos/{REPO}/git/commits", "--input", "-"],
                         input_bytes=commit_payload, timeout=300)
    new_sha = new_commit["sha"]
    print(f"finalize: commit {new_sha}", flush=True)
    # Re-check main has not moved since we read it; if it has, abort without patching.
    head2 = gh_json([f"repos/{REPO}/git/refs/heads/main", "--jq", ".object.sha"])
    head2_sha = head2 if isinstance(head2, str) else head2.get("sha")
    if head2_sha != head_sha:
        raise RuntimeError(
            f"finalize: main moved during finalize ({head_sha} -> {head2_sha}); "
            f"commit {new_sha} created but ref NOT patched -- re-run with "
            "--finalize-only to rebase on the new HEAD")
    patch_payload = json.dumps({"sha": new_sha, "force": False}).encode()
    gh_json([f"repos/{REPO}/git/refs/heads/main", "--method", "PATCH", "--input", "-"],
            input_bytes=patch_payload, timeout=300)
    print(f"finalize: main patched to {new_sha}", flush=True)
    # Read-back verification.
    check = gh_json([f"repos/{REPO}/git/refs/heads/main", "--jq", ".object.sha"])
    check_sha = check if isinstance(check, str) else check.get("sha")
    if check_sha != new_sha:
        raise RuntimeError(f"finalize: read-back mismatch -- main is {check_sha}, expected {new_sha}")
    print(f"finalize: VERIFIED -- remote main is {new_sha}", flush=True)
    return new_sha


def merge_states(paths):
    """Merge per-shard state files into one state dict (for finalize)."""
    merged = {"chunks": {}}
    for p in paths:
        if not os.path.exists(p):
            continue
        with open(p) as f:
            s = json.load(f)
        merged["chunks"].update(s.get("chunks", {}))
    return merged


def main():
    ap = argparse.ArgumentParser(
        description="Stream WAI-NSFW v14.0 weights into the repo in 10 MB pieces.")
    ap.add_argument("--limit", type=int, default=None,
                    help="upload only the first N chunks in the range (test mode)")
    ap.add_argument("--start", type=int, default=1,
                    help="first chunk index (1-based, default 1) -- shard range start")
    ap.add_argument("--end", type=int, default=CHUNK_COUNT,
                    help="last chunk index (1-based inclusive, default all) -- shard range end")
    ap.add_argument("--state", default=None,
                    help="state file path (default: ~/workspace/wai-split-work/upload_state.json)")
    ap.add_argument("--merge-finalize", nargs="*", default=None,
                    help="merge the given state files, then finalize (no upload)")
    ap.add_argument("--finalize-only", action="store_true",
                    help="skip upload; build manifest + tree/commit/ref from state")
    ap.add_argument("--dry-run", action="store_true",
                    help="print the plan and exit")
    args = ap.parse_args()
    state_path = args.state or STATE_PATH
    print(f"model: {MODEL_NAME} v{MODEL_VERSION} ({MODEL_SIZE} bytes, "
          f"{CHUNK_COUNT} x 10 MB chunks)", flush=True)
    print(f"source: {HF_URL}", flush=True)
    if args.dry_run:
        print(f"chunk 1: bytes 0-{chunk_size(0) - 1} -> {CHUNK_DIR}/{chunk_name(0)}", flush=True)
        print(f"chunk {CHUNK_COUNT}: bytes {chunk_range(CHUNK_COUNT - 1)[0]}-"
              f"{chunk_range(CHUNK_COUNT - 1)[1]} -> {CHUNK_DIR}/{chunk_name(CHUNK_COUNT - 1)}",
              flush=True)
        print("dry run -- nothing uploaded.", flush=True)
        return 0
    remaining = rate_limit_remaining()
    print(f"GitHub rate limit remaining: {remaining}", flush=True)
    if remaining < 200:
        print("RATE LIMIT LOW -- stopping cleanly. Re-run later to resume.", flush=True)
        return 2
    if args.merge_finalize is not None:
        paths = args.merge_finalize or [STATE_PATH]
        state = merge_states(paths)
        print(f"merge-finalize: {len(state['chunks'])}/{CHUNK_COUNT} chunks from "
              f"{len(paths)} state files", flush=True)
        if len(state["chunks"]) < CHUNK_COUNT:
            print("INCOMPLETE -- finalize refused. Upload the missing chunks first.",
                  flush=True)
            return 1
        save_state(state, STATE_PATH)
        new_sha = finalize(state)
        print(f"DONE -- landed commit {new_sha}", flush=True)
        return 0
    state = load_state(state_path)
    print(f"resume: {len(state['chunks'])} chunks in this state file; "
          f"range {args.start}-{args.end}", flush=True)
    is_shard = (args.start != 1 or args.end != CHUNK_COUNT)
    if not args.finalize_only:
        indices = list(range(args.start - 1, args.end))
        if args.limit:
            indices = indices[:args.limit]
        for i in indices:
            if str(i) in state["chunks"]:
                continue
            print(f"chunk {i + 1}/{CHUNK_COUNT} ({chunk_name(i)}, {chunk_size(i)} bytes)...",
                  flush=True)
            try:
                data = download_chunk(i)
            except Exception as e:
                print(f"STOP: {e}", flush=True)
                save_state(state, state_path)
                return 1
            sha256 = hashlib.sha256(data).hexdigest()
            try:
                blob_sha = upload_blob(data)
            except RuntimeError as e:
                msg = str(e)
                print(f"STOP: blob upload failed: {msg}", flush=True)
                if "403" in msg or "rate limit" in msg.lower():
                    print("GitHub rate limit hit -- stopping cleanly. Re-run to resume.",
                          flush=True)
                save_state(state, state_path)
                return 1
            state["chunks"][str(i)] = {"blob_sha": blob_sha, "sha256": sha256,
                                        "size": len(data)}
            save_state(state, state_path)
            print(f"  uploaded blob {blob_sha} sha256 {sha256[:16]}...", flush=True)
            # Periodic rate-limit check (every 50 chunks).
            if (i + 1) % 50 == 0:
                remaining = rate_limit_remaining()
                print(f"  rate limit remaining: {remaining}", flush=True)
                if remaining < 100:
                    print("RATE LIMIT LOW -- stopping cleanly. Re-run to resume.", flush=True)
                    return 2
        print(f"upload: {len(state['chunks'])} chunks in this state file", flush=True)
    if is_shard:
        print(f"SHARD {args.start}-{args.end} done ({len(state['chunks'])} chunks in "
              "this state file). Finalize is a separate step after all shards finish.",
              flush=True)
        return 0
    if args.limit and len(state["chunks"]) < CHUNK_COUNT:
        print(f"--limit {args.limit} reached; {len(state['chunks'])}/{CHUNK_COUNT} chunks "
              "uploaded. Re-run without --limit to continue.", flush=True)
        return 0
    if len(state["chunks"]) < CHUNK_COUNT:
        print(f"INCOMPLETE: {len(state['chunks'])}/{CHUNK_COUNT} chunks uploaded; "
              "finalize refused. Re-run to continue.", flush=True)
        return 1
    new_sha = finalize(state)
    print(f"DONE -- landed commit {new_sha}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
