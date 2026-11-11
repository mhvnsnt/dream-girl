"""Dream Girl — production pipeline as a LangGraph StateGraph.

Mirrors the show's REAL pipeline (docs/BIBLE.md PRODUCTION ORDER +
episodes/ep01/PRODUCTION-PLAN.md):
  intake (owner order) -> script -> manga storyboard (the storyboard IS a manga)
  -> art generation routing -> QA validator -> OWNER GATE -> CAST.md log

Pattern follows mhvnsnt/mguide src/mguide/graph.py (TypedDict state, plain
node functions, StateGraph, checkpointer) and adds LangGraph's human-in-the-loop
interrupt at the owner gate: NOTHING ships without the owner's verdict.
Checkpointed per thread via InMemorySaver (swap for SqliteSaver in production).

Art routes named here are the repo's real routes:
  - AI Horde WAI-NSFW-illustrious-SDXL img2img (docs/production/UNCENSORED-IMAGE-PIPELINE.md,
    tools/image-routes/horde_wai.py) — the uncensored/photo-driven route
  - Argon/Gemini settei (owner's own route; owner-delivered sheets are canon)
  - Built-in generator — clothed wardrobe sheets (refuses some content classes; see CAST)
  - Kontext tight-crop edits — small repairs only (full-body redraws redesign the character)
QA checks are the show's standing gates: skin-tone lock, anchor check,
likeness gate (vs the character spec's forefront likeness), clean-extraction
standard (no rectangle crops carrying sheet paper/words).
"""
import json, pathlib
from typing import TypedDict, List, Optional
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt

HERE = pathlib.Path(__file__).resolve().parent
SPECS_DIR = HERE.parent / "characters"

def load_spec(char_id: str) -> Optional[dict]:
    p = SPECS_DIR / f"{char_id}.json"
    return json.loads(p.read_text()) if p.exists() else None

class CutState(TypedDict, total=False):
    cut_id: str
    owner_order: str            # the intake: what the owner actually ordered
    characters: List[str]       # character spec ids appearing in the cut
    script: str
    storyboard: str             # manga storyboard reference
    art_route: str              # chosen generation route (see module docstring)
    art_assets: List[str]
    qa: dict                    # {skin_lock, anchors, likeness, extraction, verdict}
    owner_verdict: Optional[str]
    cast_log_entry: str
    status: str

def intake(s: CutState):
    chars = s.get("characters", [])
    missing = [c for c in chars if load_spec(c) is None]
    if missing:
        return {"status": f"INTAKE HOLD — no character spec for: {', '.join(missing)} (specs live in production/agent-studio/characters/)"}
    return {"status": "intake ok — order recorded verbatim; specs loaded for: " + ", ".join(chars)}

def script(s: CutState):
    return {"script": f"[{s['cut_id']}] script beat from owner order: {s.get('owner_order','')[:120]}"}

def manga_storyboard(s: CutState):
    # PRODUCTION ORDER law: the storyboard is a MANGA before any anime frame exists.
    return {"storyboard": f"[{s['cut_id']}] manga storyboard panels drafted from the script beat (B&W manga over pink for intro language; episode body in full color anime language)"}

def art_route(s: CutState):
    order = (s.get("owner_order") or "").lower()
    if any(w in order for w in ["uncensored", "spicy", "base body", "base-body", "refused"]):
        route = "horde-wai (docs/production/UNCENSORED-IMAGE-PIPELINE.md — WAI-NSFW-illustrious-SDXL img2img, denoise 0.45/0.52)"
    elif any(w in order for w in ["settei", "turnaround"]):
        route = "argon-settei (owner's Gemini/Argon route; owner-delivered sheets are canon) OR built-in sheets if clothed"
    elif any(w in order for w in ["repair", "fix"]):
        route = "kontext-tight-crop (small repairs only — full-body Kontext redraws redesign the character)"
    else:
        route = "built-in sheets (clothed work) with horde-wai fallback per ROUTE-SWITCHING LAW"
    return {"art_route": route, "art_assets": [f"{s['cut_id']}-asset-pending-via:{route.split(' ')[0]}"]}

def qa(s: CutState):
    checks = {}
    for cid in s.get("characters", []):
        spec = load_spec(cid) or {}
        checks[cid] = {
            "skin_lock": spec.get("skinLock", "MISSING"),
            "anchors_to_check": len(spec.get("anchors", [])),
            "likeness_gate_against": (spec.get("forefrontLikeness") or ["MISSING"])[0],
        }
    return {"qa": {
        "per_character": checks,
        "extraction_standard": "clean extraction only — segmentation + component cleanup + parent eye-check; rectangle crops carrying sheet words/boxes/paper FAIL",
        "verdict": "PASS-TO-OWNER (automated pre-checks recorded; the likeness/skin verdict itself is made by eye against the forefront likeness, then by the owner)",
    }}

def owner_gate(s: CutState):
    # HUMAN-IN-THE-LOOP: execution pauses here until the owner answers.
    verdict = interrupt({
        "gate": "OWNER GATE",
        "cut_id": s.get("cut_id"),
        "qa": s.get("qa", {}),
        "instruction": "Nothing ships without the owner's verdict. Resume with Command(resume='approve' | 'reject').",
    })
    return {"owner_verdict": verdict, "status": "owner approved" if verdict == "approve" else "owner rejected"}

def cast_log(s: CutState):
    if s.get("owner_verdict") != "approve":
        return {"cast_log_entry": "", "status": "closed — rejected at owner gate; nothing logged as shipped"}
    entry = (f"## {s['cut_id']} — pipeline run: script -> manga storyboard -> art via {s.get('art_route','?')} "
             f"-> QA pass-to-owner -> OWNER APPROVED -> logged. Assets: {', '.join(s.get('art_assets', []))}")
    return {"cast_log_entry": entry, "status": "shipped + logged (CAST.md append is the landing step)"}

def build():
    g = StateGraph(CutState)
    for name, fn in [("intake", intake), ("script", script), ("manga_storyboard", manga_storyboard),
                     ("art_route", art_route), ("qa", qa), ("owner_gate", owner_gate), ("cast_log", cast_log)]:
        g.add_node(name, fn)
    order = ["intake", "script", "manga_storyboard", "art_route", "qa", "owner_gate", "cast_log"]
    g.add_edge(START, order[0])
    for a, b in zip(order, order[1:]):
        g.add_edge(a, b)
    g.add_edge(order[-1], END)
    return g.compile(checkpointer=InMemorySaver())

APP = build()

if __name__ == "__main__":
    out = APP.invoke({"cut_id": "cut-demo", "owner_order": "demo order", "characters": ["tammy"]},
                     config={"configurable": {"thread_id": "demo"}})
    print(out.get("__interrupt__", out.get("status")))
