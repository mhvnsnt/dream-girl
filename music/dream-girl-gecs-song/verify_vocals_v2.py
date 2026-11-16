#!/usr/bin/env python3
"""Verify the gecs v2 vocals JSONs (read-only).

EN line: every multi-syllable word split across notes must carry a valid
syllabic sequence (begin [middle...] end); single-syllable notes must be
`single`. Counts group errors. Also reports note count + pitch range.
JP romaji JSON: line 2 notes carry romaji `word` per note; line 1 must be
identical to the EN JSON's line 1.
Usage: verify_vocals_v2.py <vocals.json> [jp-romaji.json]
Exit 0 only if EN has 0 group errors and the pitch range is in the v2
tenor band (MIDI 60-70); JP file, if given, must exist and parse.
"""
import json
import sys


def check_en(doc):
    notes = doc["lines"][0]["notes"]
    pitches = [n["pitch"] for n in notes]
    print(f"EN: {len(notes)} notes, pitch {min(pitches)}-{max(pitches)} "
          f"(MIDI), median {sorted(pitches)[len(pitches)//2]}")
    # group consecutive notes by word OCCURRENCE. A note whose syllable IS
    # the whole word (syllable == word, hyphen False) is a standalone
    # single-word occurrence -- even when the same word repeats in a row
    # ("go go go go" is four singles, not one word split across 4 notes).
    # Only fragment notes (syllable != word) group with adjacent notes
    # sharing the same word.
    groups, cur = [], []
    for n in notes:
        if n.get("melisma"):
            if cur:
                groups.append(cur)
                cur = []
            continue
        w = n.get("word")
        if n.get("syllable") == w:
            if cur:
                groups.append(cur)
                cur = []
            groups.append([n])
        else:
            if cur and cur[-1].get("word") != w:
                groups.append(cur)
                cur = []
            cur.append(n)
    if cur:
        groups.append(cur)
    errs = 0
    marked = 0
    for g in groups:
        syl = [n.get("syllabic") for n in g]
        marked += sum(1 for s in syl if s)
        if len(g) == 1:
            if syl != ["single"]:
                print(f"  GROUP-ERR single-note word {g[0].get('word')!r}: {syl}")
                errs += 1
        else:
            ok = syl[0] == "begin" and syl[-1] == "end" and all(
                s == "middle" for s in syl[1:-1])
            if not ok:
                print(f"  GROUP-ERR word {g[0].get('word')!r} ({len(g)} notes): {syl}")
                errs += 1
    print(f"EN: {len(groups)} word groups, {marked}/{len(notes)} notes carry "
          f"syllabic marks, {errs} group errors")
    return errs, min(pitches), max(pitches)


def main():
    doc = json.loads(open(sys.argv[1]).read())
    errs, lo, hi = check_en(doc)
    if len(sys.argv) > 2:
        jp = json.loads(open(sys.argv[2]).read())
        en_line1 = doc["lines"][0]["notes"]
        jp_line1 = jp["lines"][0]["notes"]
        same = len(en_line1) == len(jp_line1) and all(
            a.get("pitch") == b.get("pitch") and a.get("when") == b.get("when")
            for a, b in zip(en_line1, jp_line1))
        jp_notes = jp["lines"][1]["notes"]
        print(f"JP: line1 identical to EN line1: {same}; "
              f"JP line2: {len(jp_notes)} notes, "
              f"pitch {min(n['pitch'] for n in jp_notes)}-"
              f"{max(n['pitch'] for n in jp_notes)}")
        if not same:
            errs += 1
    ok = errs == 0 and 60 <= lo and hi <= 70
    print("VERIFY:", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
