#!/usr/bin/env python3
"""Smoke test: run the FULL production pipeline with a dummy cut and prove
it STOPS at the owner gate (interrupt), then resume with an approval and
prove the CAST log node runs. Run with a python that has langgraph installed, e.g.:
  ~/workspace/mguide/.venv/bin/python smoke_test.py

Full chain (deep-wire 2026-11-11):
  intake -> series_composition -> script -> manga_storyboard -> art_route
  -> layout -> key_animation (genga) -> inbetween (douga) -> cleanup (shiage)
  -> coloring -> backgrounds -> compositing -> fx -> sound_voiceover
  -> edit_post -> qa -> OWNER GATE -> cast_log

EP1 is three parts (owner 2026-11-11 13:43 CT): EP1-P1 (boarded 11:00),
EP1-P2 (remaining ~11:00 of the 22:00 draft), EP1-P3 (the storyboard's
diary-travels story, the morning after, boarded as-is ~10:00). The dummy
cut below is EP1-P1; a second dummy proves Part 2 records its board as
NOT YET BOARDED instead of inventing one; a third proves Part 3 records
its board as the storyboard's Acts 1–3.
"""
from langgraph.types import Command
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from graph import APP, STAGE_ORDER

cfg = {"configurable": {"thread_id": "smoke-001"}}
dummy = {"cut_id": "ep01-p1-cutSMOKE", "part": "EP1-P1", "episode": "EP1",
         "duration_sec": 4, "rate": "on-twos",
         "owner_order": "Tammy idle beat, spicy portrait route test",
         "characters": ["tammy", "janae"]}

out = APP.invoke(dummy, config=cfg)
intr = out.get("__interrupt__")
assert intr, "FAIL: graph did not stop at the owner gate"
print(f"CHAIN: {' -> '.join(STAGE_ORDER)}")
print("STEP 1 — ran intake -> ... -> edit_post -> qa (full chain, 18 stages)")
print(f"  part: {out.get('part')}  episode: {out.get('episode')}")
print(f"  series_composition: {out.get('series_composition','')[:110]}...")
print(f"  storyboard: {out.get('storyboard','')[:110]}...")
print(f"  art_route chosen: {out.get('art_route')}")
print(f"  layout: {out.get('layout','')[:80]}...")
print(f"  genga keys: {out.get('genga_keys')}")
print(f"  drawing_count: {out.get('drawing_count')}")
print(f"  shiage: {out.get('shiage','')[:80]}...")
print(f"  coloring: {out.get('coloring','')[:80]}...")
print(f"  backgrounds: {out.get('backgrounds','')[:80]}...")
print(f"  composite: {out.get('composite','')[:80]}...")
print(f"  fx: {out.get('fx','')[:80]}...")
print(f"  sound voiceover rows: {[(r['character'], r['voice_profile'], r['sample_status'][:30]) for r in out['sound']['voiceover_sheet_rows']]}")
print(f"  edit_post: {out.get('edit_post','')[:80]}...")
print(f"  qa verdict: {out['qa']['verdict']}")
print(f"  qa drawing_count_check: {out['qa']['drawing_count_check'][:110]}...")
# Every stage field must be present before the gate — nothing skipped.
for field in ["series_composition", "script", "storyboard", "art_route", "layout",
              "genga_keys", "drawing_count", "shiage", "coloring", "backgrounds",
              "composite", "fx", "sound", "edit_post", "qa"]:
    assert field in out and out[field], f"FAIL: stage field {field} missing/empty before owner gate"
# Drawing-count math: 4 s on twos = 48 character drawings expected (CUT 001R rate).
assert out["drawing_count"]["expected_character_drawings"] == 48, "FAIL: 4 s on twos must expect 48 drawings"
assert out["drawing_count"]["claimed_character_drawings"] == 0, "FAIL: dummy claims no drawings — must record 0, not invent any"
# Voiceover rows feed the voice-weights system: profile slots resolve, no voice claimed fitted.
for row in out["sound"]["voiceover_sheet_rows"]:
    assert row["voice_profile"] in ("tammy", "janae"), f"FAIL: bad VOX slot {row}"
    assert row["owner_sample_verdict"].startswith("not heard"), "FAIL: smoke test must never claim a voice heard/approved"
print("STEP 2 — STOPPED AT OWNER GATE: interrupt payload gate="
      f"{intr[0].value['gate']} cut={intr[0].value['cut_id']} part={intr[0].value['part']}")
assert "cast_log_entry" not in out or not out.get("cast_log_entry"), "FAIL: cast_log ran before the owner verdict"
print("  cast_log has NOT run — nothing ships before the owner. OK.")

out2 = APP.invoke(Command(resume="approve"), config=cfg)
print(f"STEP 3 — resumed with owner verdict: {out2.get('owner_verdict')}")
print(f"  final status: {out2.get('status')}")
print(f"  cast_log_entry: {out2.get('cast_log_entry')[:200]}...")
assert out2.get("owner_verdict") == "approve" and out2.get("cast_log_entry")
assert "EP1-P1" in out2["cast_log_entry"] and "douga" in out2["cast_log_entry"], "FAIL: cast log must name the part and the full chain"
print("SMOKE TEST PASS (P1) — the graph runs the full chain, stops at the owner gate, and only logs after approval.")

# Part 2: same chain, board honestly recorded as not yet boarded.
cfg2 = {"configurable": {"thread_id": "smoke-002"}}
dummy2 = {"cut_id": "ep01-p2-cutSMOKE", "part": "EP1-P2", "episode": "EP1",
          "duration_sec": 4, "rate": "on-twos",
          "owner_order": "Part 2 dummy beat", "characters": ["tammy"]}
out3 = APP.invoke(dummy2, config=cfg2)
assert out3.get("__interrupt__"), "FAIL: P2 run did not stop at the owner gate"
assert "NOT YET BOARDED" in out3.get("storyboard", ""), "FAIL: P2 must record its board as not yet boarded, not invent one"
assert "NOT YET BOARDED" in out3.get("series_composition", ""), "FAIL: P2 composition must record the board as not yet boarded"
print("SMOKE TEST PASS (P2) — Part 2 runs the same chain and honestly records its storyboard as not yet boarded.")
# Part 3: same chain, board honestly recorded as the storyboard's Acts 1-3.
cfg3 = {"configurable": {"thread_id": "smoke-003"}}
dummy3 = {"cut_id": "ep01-p3-cutSMOKE", "part": "EP1-P3", "episode": "EP1",
          "duration_sec": 4, "rate": "on-twos",
          "owner_order": "Part 3 dummy beat", "characters": ["tammy"]}
out4 = APP.invoke(dummy3, config=cfg3)
assert out4.get("__interrupt__"), "FAIL: P3 run did not stop at the owner gate"
assert "Part 3 boarded" in out4.get("storyboard", ""), "FAIL: P3 must record its board as the storyboard Acts 1-3"
assert "Part 3 boarded" in out4.get("series_composition", ""), "FAIL: P3 composition must record the board"
print("SMOKE TEST PASS (P3) — Part 3 runs the same chain and records its board as the storyboard's Acts 1-3, drawn as-is.")
print("SMOKE TEST PASS — full chain, all three EP1 parts, owner gate holds.")
