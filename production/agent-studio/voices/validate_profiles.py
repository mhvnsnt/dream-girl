#!/usr/bin/env python3
"""Validate Dream Girl voice_profiles.json — stdlib only, no dependencies.

Checks the profile file against the rules in voice_profiles.schema.json by hand
(so it runs on any Python 3.10+ without jsonschema installed):
  - top-level shape, system == "chatterbox", version >= 1
  - exactly the 8 cast ids, unique, lowercase alphanumeric
  - every character has role_summary, voice_design (pitch/pace/energy/tone/
    emotion_range/speech_habits), prosody (exaggeration + cfg_weight in [0,1],
    variant in original/turbo/nano), reference (status in missing/held/stand-in),
    proof_line, proof_status, consent
  - form_presets (Quezada, Ozzie) have exaggeration/cfg_weight in [0,1]
  - exaggeration never above 0.8 (above that Chatterbox gets unstable per the
    upstream docs — a profile asking for more is a profile error, not a render)
  - no profile claims a celebrity voice donor (hard rule: Enzo Amore, Lio Rush,
    Damian Priest, Shotzi, Keiji Mutoh, Bill $aber are never Dream Girl donors)

Usage:
    python3 validate_profiles.py [path/to/voice_profiles.json]
Exit 0 = all checks pass. Prints a per-character summary.
"""

import json
import sys
from pathlib import Path

EXPECTED_IDS = ["tammy", "janae", "freakyt", "quezada", "ozzie", "montray", "boochie", "terico"]
BANNED_DONORS = ["enzo amore", "lio rush", "damian priest", "shotzi", "keiji mutoh", "muta", "bill $aber", "billsaber"]
VOICE_DESIGN_KEYS = ["pitch", "pace", "energy", "tone", "emotion_range", "speech_habits"]
VARIANTS = {"original", "turbo", "nano"}
REF_STATUSES = {"missing", "held", "stand-in"}
PROOF_STATUSES = {"not_rendered", "rendered", "owner_approved"}


def fail(errors, msg):
    errors.append(msg)


def check_number(errors, where, value, lo=0.0, hi=1.0):
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        fail(errors, f"{where}: not a number ({value!r})")
        return
    if not (lo <= value <= hi):
        fail(errors, f"{where}: {value} outside [{lo}, {hi}]")


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("voice_profiles.json")
    errors = []
    try:
        data = json.loads(path.read_text())
    except Exception as e:  # noqa: BLE001 - report, don't crash
        print(f"FATAL: cannot read {path}: {e}")
        return 2

    if not isinstance(data, dict):
        print("FATAL: top level is not an object")
        return 2
    if data.get("system") != "chatterbox":
        fail(errors, f"system is {data.get('system')!r}, expected 'chatterbox'")
    if not isinstance(data.get("version"), int) or data.get("version", 0) < 1:
        fail(errors, f"version is {data.get('version')!r}, expected int >= 1")

    chars = data.get("characters")
    if not isinstance(chars, list):
        print("FATAL: characters is not a list")
        return 2
    ids = [c.get("id") for c in chars if isinstance(c, dict)]
    if ids != EXPECTED_IDS:
        fail(errors, f"character ids {ids} != expected {EXPECTED_IDS}")

    for c in chars:
        if not isinstance(c, dict):
            fail(errors, "a character entry is not an object")
            continue
        cid = c.get("id", "?")
        for key in ("name", "on_show_name", "role_summary", "proof_line", "consent"):
            if not isinstance(c.get(key), str) or not c[key].strip():
                fail(errors, f"{cid}: {key} missing/empty")
        vd = c.get("voice_design")
        if not isinstance(vd, dict):
            fail(errors, f"{cid}: voice_design missing")
        else:
            for key in VOICE_DESIGN_KEYS:
                if not isinstance(vd.get(key), str) or not vd[key].strip():
                    fail(errors, f"{cid}: voice_design.{key} missing/empty")
        pr = c.get("prosody")
        if not isinstance(pr, dict):
            fail(errors, f"{cid}: prosody missing")
        else:
            check_number(errors, f"{cid}.prosody.exaggeration", pr.get("exaggeration"))
            check_number(errors, f"{cid}.prosody.cfg_weight", pr.get("cfg_weight"))
            if isinstance(pr.get("exaggeration"), (int, float)) and pr["exaggeration"] > 0.8:
                fail(errors, f"{cid}: exaggeration {pr['exaggeration']} > 0.8 (unstable band)")
            if pr.get("variant") not in VARIANTS:
                fail(errors, f"{cid}: prosody.variant {pr.get('variant')!r} not in {sorted(VARIANTS)}")
        for preset_name, preset in (c.get("form_presets") or {}).items():
            check_number(errors, f"{cid}.form_presets.{preset_name}.exaggeration", preset.get("exaggeration"))
            check_number(errors, f"{cid}.form_presets.{preset_name}.cfg_weight", preset.get("cfg_weight"))
        ref = c.get("reference")
        if not isinstance(ref, dict) or ref.get("status") not in REF_STATUSES:
            fail(errors, f"{cid}: reference.status {ref.get('status') if isinstance(ref, dict) else ref!r} not in {sorted(REF_STATUSES)}")
        if c.get("proof_status") not in PROOF_STATUSES:
            fail(errors, f"{cid}: proof_status {c.get('proof_status')!r} not in {sorted(PROOF_STATUSES)}")
        blob = json.dumps(c).lower()
        for banned in BANNED_DONORS:
            if banned in blob:
                fail(errors, f"{cid}: banned donor name present ({banned})")

    if errors:
        print(f"FAIL: {len(errors)} error(s) in {path}")
        for e in errors:
            print("  -", e)
        return 1
    print(f"PASS: {len(chars)} character profile(s), 0 error(s) — {path}")
    for c in chars:
        pr = c["prosody"]
        print(f"  {c['id']:8s} ex={pr['exaggeration']:<4} cfg={pr['cfg_weight']:<4} variant={pr['variant']:<8} ref={c['reference']['status']:<8} proof={c['proof_status']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
