#!/usr/bin/env python3
"""STANDARDS RATCHET — nothing may drop below a standard once it is set.

Owner (2026-12-18, verbatim): "each time we up the standard, create a gate, create a standard,
something that we cannot regress past, like underneath."

Reads docs/production/STANDARDS-LEDGER.json and docs/production/standards-floor.json and fails when:
  1. a standard that was ever locked (standards-floor.json "locked") is gone from the ledger;
  2. a standard has a command gate that is missing from .mspawn/still_works.txt or from
     .github/workflows/ci.yml (a gate that never runs is no gate);
  3. a measured number is below its floor (the best value it ever reached);
  4. a floor in the ledger is lower than the floor recorded in standards-floor.json (floors only go up).

  python3 tools/standards/ratchet.py            check (exit 1 on any problem)
  python3 tools/standards/ratchet.py --lock     after raising a standard: lock every ledger id and
                                                raise each floor to today's measured value (never lowers)
Writes docs/production/evidence/standards-ratchet.txt.
"""
import json, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
LEDGER = os.path.join(ROOT, "docs/production/STANDARDS-LEDGER.json")
FLOOR = os.path.join(ROOT, "docs/production/standards-floor.json")
EVID = os.path.join(ROOT, "docs/production/evidence/standards-ratchet.txt")


def measure(m, ledger):
    if m.startswith("drawings:"):
        sys.path.insert(0, os.path.join(ROOT, "tools/drawings"))
        import drawing_rate
        spec = drawing_rate.load_spec(os.path.join(ROOT, m.split(":", 1)[1]))
        _, _, changes = drawing_rate.count(spec, out=lambda *a: None)
        return changes if isinstance(changes, (int, float)) else len(changes)
    if m.startswith("room_unique:"):
        ri = json.load(open(os.path.join(ROOT, "production/backgrounds/textures/ROOM-ITEMS.json")))
        allit = [i for lst in ri["rooms"][m.split(":", 1)[1]].values() for i in lst]
        return len(set(allit)) if len(set(allit)) == len(allit) else 0
    reg = json.load(open(os.path.join(ROOT, "production/backgrounds/textures/POSTER-WALLS.json")))
    if m.startswith("wall_unique:"):
        return len(set(reg["walls"][m.split(":", 1)[1]]["posters"]))
    if m == "pool_size":
        return len(reg["pool"])
    if m == "ledger_size":
        return len(ledger["standards"])
    raise SystemExit(f"unknown measure {m}")


def main():
    lock = "--lock" in sys.argv
    ledger = json.load(open(LEDGER))
    floor = json.load(open(FLOOR)) if os.path.exists(FLOOR) else {"locked": [], "floors": {}}
    still = open(os.path.join(ROOT, ".mspawn/still_works.txt")).read()
    ci = open(os.path.join(ROOT, ".github/workflows/ci.yml")).read()
    ids = [s["id"] for s in ledger["standards"]]
    probs, lines = [], []

    for gone in [i for i in floor["locked"] if i not in ids]:
        probs.append(f"standard '{gone}' was locked and is gone from the ledger")
    for s in ledger["standards"]:
        g = s.get("gate", {})
        if g.get("kind") == "command":
            run = g["run"]
            if run not in still:
                probs.append(f"{s['id']}: gate '{run}' is not in .mspawn/still_works.txt")
            if run not in ci:
                probs.append(f"{s['id']}: gate '{run}' is not in .github/workflows/ci.yml")
        elif g.get("kind") == "review":
            if not g.get("how"):
                probs.append(f"{s['id']}: review gate says nothing about how it is reviewed")
        else:
            probs.append(f"{s['id']}: no gate")
        lines.append(f"standard {s['id']:28s} gate: {g.get('run') or 'review: ' + g.get('how', '')[:60]}")

    new_floors = dict(floor["floors"])
    for f in ledger["floors"]:
        rec = floor["floors"].get(f["id"])
        if rec is not None and f["best"] < rec:
            probs.append(f"floor {f['id']}: ledger says {f['best']} but it already reached {rec}; floors only go up")
        try:
            val = measure(f["measure"], ledger)
        except Exception as e:  # a measure that can't run is a failure, not a pass
            probs.append(f"floor {f['id']}: could not measure ({e})"); continue
        need = max(f["best"], rec or 0)
        ok = val >= need
        lines.append(f"floor {f['id']:20s} now {val} / floor {need} {'OK' if ok else 'BELOW FLOOR'}  ({f['what']})")
        if not ok:
            probs.append(f"floor {f['id']}: {f['what']} is {val}, below its floor {need}")
        new_floors[f["id"]] = max(need, val)

    if lock and not probs:
        floor = {"locked": sorted(set(floor["locked"]) | set(ids)), "floors": new_floors}
        json.dump(floor, open(FLOOR, "w"), indent=1); open(FLOOR, "a").write("\n")
        lines.append("locked: " + ", ".join(floor["locked"]))

    out = "\n".join(lines + [f"PROBLEM: {p}" for p in probs] + [f"STANDARDS RATCHET DONE problems={len(probs)}"])
    os.makedirs(os.path.dirname(EVID), exist_ok=True)
    open(EVID, "w").write(out + "\n")
    print(out)
    sys.exit(1 if probs else 0)


if __name__ == "__main__":
    main()
