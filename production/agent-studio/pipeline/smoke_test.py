#!/usr/bin/env python3
"""Smoke test: run the pipeline with a dummy cut and prove it STOPS at the
owner gate (interrupt), then resume with an approval and prove the CAST log
node runs. Run with a python that has langgraph installed, e.g.:
  ~/workspace/mguide/.venv/bin/python smoke_test.py"""
from langgraph.types import Command
from graph import APP

cfg = {"configurable": {"thread_id": "smoke-001"}}
dummy = {"cut_id": "ep01-cutSMOKE", "owner_order": "Tammy idle beat, spicy portrait route test",
         "characters": ["tammy", "janae"]}

out = APP.invoke(dummy, config=cfg)
intr = out.get("__interrupt__")
assert intr, "FAIL: graph did not stop at the owner gate"
print("STEP 1 — ran intake->script->manga_storyboard->art_route->qa")
print(f"  art_route chosen: {out.get('art_route')}")
print(f"  qa verdict: {out['qa']['verdict']}")
print(f"STEP 2 — STOPPED AT OWNER GATE: interrupt payload gate={intr[0].value['gate']} cut={intr[0].value['cut_id']}")
assert "cast_log_entry" not in out or not out.get("cast_log_entry"), "FAIL: cast_log ran before the owner verdict"
print("  cast_log has NOT run — nothing ships before the owner. OK.")

out2 = APP.invoke(Command(resume="approve"), config=cfg)
print(f"STEP 3 — resumed with owner verdict: {out2.get('owner_verdict')}")
print(f"  final status: {out2.get('status')}")
print(f"  cast_log_entry: {out2.get('cast_log_entry')[:100]}...")
assert out2.get("owner_verdict") == "approve" and out2.get("cast_log_entry")
print("SMOKE TEST PASS — the graph stops at the owner gate and only logs after approval.")
