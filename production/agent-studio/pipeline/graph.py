"""Dream Girl — production pipeline as a LangGraph StateGraph.

Full production line (deep-wire, 2026-11-11). Mirrors the show's REAL
pipeline (docs/BIBLE.md PRODUCTION ORDER + episodes/ep01/PRODUCTION-PLAN.md
+ docs/ANIME-PRODUCTION-STANDARDS.md):
  intake (owner order) -> series composition -> script -> manga storyboard
  (e-konte; the storyboard IS a manga) -> art generation routing -> layout
  -> key animation (genga) -> in-between (douga) -> cleanup/inking (shiage)
  -> coloring -> backgrounds -> compositing -> FX -> sound/voiceover
  (feeds the voice-weights system) -> edit/post -> QA validator
  -> OWNER GATE -> CAST.md log

EP1 is THREE parts (owner 2026-11-11 13:33 CT + 13:43 CT): Part 1 = the
boarded 11:00 (storyboard e-konte v1: 57 panels / 41 cuts / 6,192
drawings); Part 2 = the remaining ~11:00 of the 22:00 script draft;
Part 3 = the storyboard's diary-page-travels story, the morning after
(Acts 1-3, Cuts 101-310, boarded as-is, ~10:00 incl. a ~0:30 cold open).
The pipeline tracks parts separately: part "EP1-P1", "EP1-P2" or "EP1-P3".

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
standard (no rectangle crops carrying sheet paper/words), and the
drawing-count check (docs/production/REAL-DRAWINGS-AND-LIKENESS-LAW.md §2:
a drawing counts only when the line art itself is a different drawing;
DIFF-REPORT.md gates consecutive pairs).

Sound/voiceover feeds the voice-weights system, it does not replace it:
docs/production/VOICE-WEIGHTS-SYSTEM.md owns the voices (Chatterbox,
one voice per character, owner gates each voice by hearing samples).
This graph's sound_voiceover node only builds the voiceover sheet rows
(line, character, VOX voice-profile slot, prosody/emotion direction,
sample status) that production/agent-studio/voices/voiceover.py renders.
Clips are built SILENT; voices/SFX/music are laid in post.

HONEST-STUB RULE for this graph: a node records its handoff (template
path, required inputs, counts, status) — it never claims an artifact
exists that does not. Where the artifact is missing (no script file, no
board for Part 2, no separate script for Part 3, no drawings drawn yet), the node says so in its
recorded status. The owner gate is the only ship gate.
"""
import json, pathlib
from typing import TypedDict, List, Optional
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt

HERE = pathlib.Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[2]
SPECS_DIR = HERE.parent / "characters"
VOICES_DIR = HERE.parent / "voices"
TEMPLATES_DIR = HERE.parent / "templates"
EP01 = REPO_ROOT / "episodes" / "ep01"
SCRIPT_FILES = {
    "EP1-P1": EP01 / "script-part1-v1.md",
    "EP1-P2": EP01 / "script-part2-v1.md",
}
STORYBOARD_FILE = EP01 / "storyboard-e-konte-v1.md"
SERIES_COMP_FILE = EP01 / "SERIES-COMPOSITION.md"

def describe_artifact(path: pathlib.Path) -> str:
    """Record whether a repo file actually exists. Never invent a path."""
    try:
        rel = path.resolve().relative_to(REPO_ROOT)
    except ValueError:
        rel = path
    if path.is_file():
        return f"EXISTS {rel} ({path.stat().st_size} B)"
    return f"MISSING {rel}"

# Drawing rates, docs/ANIME-PRODUCTION-STANDARDS.md: playback 24 fps.
RATE_DRAWINGS_PER_SEC = {"on-ones": 24, "on-twos": 12, "on-threes": 8}
DEFAULT_RATE = "on-twos"

# EP1 Part 1 board totals, per docs/CAST.md (owner-tapped 2026-11-11):
# storyboard e-konte v1, 57 panels / 41 cuts / 6,192 drawings.
EP1_P1_BOARD = {"panels": 57, "cuts": 41, "drawings": 6192, "runtime": "11:00"}

def load_spec(char_id: str) -> Optional[dict]:
    p = SPECS_DIR / f"{char_id}.json"
    return json.loads(p.read_text()) if p.exists() else None

def load_voice_profile(char_id: str) -> Optional[dict]:
    """Voice-profile slot for a character, from the voice-weights system.

    Returns the profile record (design target + prosody params) or None.
    A profile is NOT a voice: reference clips are 0/8 held at wiring time
    and no voice is 'fitted' until the owner hears a sample and says so
    (docs/production/VOICE-WEIGHTS-SYSTEM.md)."""
    p = VOICES_DIR / "voice_profiles.json"
    if not p.exists():
        return None
    data = json.loads(p.read_text())
    for c in data.get("characters", []):
        if c.get("id") == char_id:
            return c
    return None

class CutState(TypedDict, total=False):
    cut_id: str
    part: str                   # "EP1-P1", "EP1-P2" or "EP1-P3" — EP1 is three parts (owner 2026-11-11 13:43 CT)
    episode: str                # "EP1"
    duration_sec: float         # cut duration in seconds (CUT 001R: 4)
    rate: str                   # "on-twos" (default) | "on-threes" | "on-ones"
    owner_order: str            # the intake: what the owner actually ordered
    characters: List[str]       # character spec ids appearing in the cut
    series_composition: str     # composition record: episode/part structure
    script: str
    storyboard: str             # manga storyboard reference
    art_route: str              # chosen generation route (see module docstring)
    art_assets: List[str]
    layout: str                 # layout sheet record (camera + staging + bg brief)
    genga_keys: List[str]       # key-animation (genga) key list
    douga_drawings: int         # in-between (douga) drawings claimed for this cut
    drawing_count: dict         # {rate, expected, claimed, per_layer}
    shiage: str                 # cleanup/inking record
    coloring: str               # coloring record (cel-shading, palette status)
    backgrounds: str            # background plates record (fg/mid/bg + overscan)
    composite: str              # compositing record
    fx: str                     # FX layer record (sparkle/petal, Stand light-bodies)
    sound: dict                 # voiceover sheet rows feeding the voice-weights system
    edit_post: str              # edit/post record (grade, sound, conform, delivery)
    qa: dict                    # {skin_lock, anchors, likeness, extraction, drawing_count, verdict}
    owner_verdict: Optional[str]
    cast_log_entry: str
    status: str

def intake(s: CutState):
    chars = s.get("characters", [])
    missing = [c for c in chars if load_spec(c) is None]
    if missing:
        return {"status": f"INTAKE HOLD — no character spec for: {', '.join(missing)} (specs live in production/agent-studio/characters/)"}
    part = s.get("part", "EP1-P1")
    return {"status": "intake ok — order recorded verbatim; specs loaded for: " + ", ".join(chars),
            "part": part, "episode": s.get("episode", "EP1")}

def series_composition(s: CutState):
    # Audit §1 (REAL-STUDIO-GAP-AUDIT.md): series composition was MISSING.
    # This node records the composition the cut belongs to; it does not
    # invent episode structure. EP1 = three parts (owner 2026-11-11 13:43 CT):
    # Part 1 boarded 11:00, Part 2 remaining ~11:00 of the 22:00 script draft,
    # Part 3 = the storyboard's diary-travels story, the morning after, boarded as-is.
    part = s.get("part", "EP1-P1")
    if part == "EP1-P2":
        board = "Part 2 storyboard NOT YET BOARDED (next board lane per CAST.md) — no cut order until its e-konte exists"
    elif part == "EP1-P3":
        board = ("Part 3 boarded ~10:00 — storyboard Acts 1–3 (Cuts 101–310) as-is, 9:26 "
                 "+ ~0:30 cold open on the glowing diary; §1 opening + CUT 001R not replayed "
                 "(already opened Part 1)")
    else:
        board = (f"Part 1 boarded 11:00 — e-konte v1: {EP1_P1_BOARD['panels']} panels / "
                 f"{EP1_P1_BOARD['cuts']} cuts / {EP1_P1_BOARD['drawings']} drawings")
    runtime = "~10:00" if part == "EP1-P3" else "11:00"
    return {"series_composition": (
        f"[{s['cut_id']}] {s.get('episode', 'EP1')} {part} — runtime target {runtime} per part. "
        f"{board}. {describe_artifact(SERIES_COMP_FILE)}. Composition source: docs/BIBLE.md (presence poles, hierarchy) + "
        f"docs/VISION.md (diary/pink packaging, B&W manga intro pulling into color) + "
        f"episodes/ep01/PRODUCTION-PLAN.md (one cut at a time; owner approves each cut before the next). "
        f"Template: production/agent-studio/templates/cut-tracking-sheet-template.md.")}

def script(s: CutState):
    part = s.get("part", "EP1-P1")
    if part == "EP1-P3":
        rec = ("Part 3 has no separate script file — it IS the storyboard Acts 1–3 "
               f"(Cuts 101–310), boarded as-is ({describe_artifact(STORYBOARD_FILE)})")
    else:
        path = SCRIPT_FILES.get(part)
        rec = describe_artifact(path) if path is not None else f"MISSING no script mapping for part {part}"
    return {"script": (
        f"[{s['cut_id']}] script beat from owner order: {s.get('owner_order','')[:120]} "
        f"(part {part}; {rec}; screenplay format per production/agent-studio/templates/script-template.md; "
        f"dialogue text is character dialogue, fed to the voiceover sheet at the sound node)")}

def manga_storyboard(s: CutState):
    # PRODUCTION ORDER law: the storyboard is a MANGA before any anime frame exists.
    part = s.get("part", "EP1-P1")
    if part == "EP1-P1":
        board_note = (f"e-konte v1: {EP1_P1_BOARD['panels']} panels / {EP1_P1_BOARD['cuts']} cuts — "
                      "cut order for Part 1 comes from this board")
    elif part == "EP1-P3":
        board_note = ("Part 3 boarded — storyboard Acts 1–3 (Cuts 101–310) as-is, 9:26 "
                      "+ ~0:30 cold open on the glowing diary; §1 opening + CUT 001R not replayed")
    else:
        board_note = "Part 2 e-konte NOT YET BOARDED — board lane owed before CUT 002+ of Part 2 can be set"
    return {"storyboard": (
        f"[{s['cut_id']}] manga storyboard panels drafted from the script beat "
        f"(B&W manga over pink for intro language; episode body in full color anime language). "
        f"{board_note}. {describe_artifact(STORYBOARD_FILE)}. "
        f"Template: production/agent-studio/templates/e-konte-storyboard-template.md; "
        f"timing in seconds + frames per panel.")}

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

def layout(s: CutState):
    # Audit §8: layout sheets were MISSING. Layout = camera, character
    # placement, background brief, timesheet (docs/ANIME-PRODUCTION-STANDARDS.md
    # stage 2; docs/production/EPISODE-PRODUCTION-CHECKLIST.md per-cut list).
    return {"layout": (
        f"[{s['cut_id']}] layout sheet REQUIRED before genga — camera angle + character placement + "
        f"background brief + timesheet. Template: production/agent-studio/templates/layout-sheet-template.md; "
        f"timesheet per docs/production/templates/TIMESHEET-NOTES.md (24 fps, 144 frames = 6 s, on-twos default). "
        f"Status: layout not yet drawn for this cut — this node records the handoff, not a finished sheet.")}

def key_animation(s: CutState):
    # Genga: the extremes of movement (ANIME-PRODUCTION-STANDARDS.md stage 4).
    # CUT 001R reference: 6 keys -> 48 drawings on twos (PRODUCTION-PLAN.md).
    return {"genga_keys": [
        f"{s['cut_id']}-genga-key-pending (keys are the extremes of the movement, drawn from settei/rig; "
        f"count set by the layout + timesheet — CUT 001R reference: 6 keys for a 4 s cut)"]}

def inbetween(s: CutState):
    # Douga: fill the timing (ANIME-PRODUCTION-STANDARDS.md stage 5).
    # Drawing-count math: rate x duration. Claimed drawings start at 0 —
    # a lane fills douga_drawings in when drawings actually exist; the QA
    # node checks expected vs claimed.
    rate = s.get("rate", DEFAULT_RATE)
    per_sec = RATE_DRAWINGS_PER_SEC.get(rate, 12)
    duration = float(s.get("duration_sec") or 4)
    expected = int(duration * per_sec)
    claimed = int(s.get("douga_drawings") or 0)
    return {"drawing_count": {
        "rate": rate,
        "duration_sec": duration,
        "expected_character_drawings": expected,
        "claimed_character_drawings": claimed,
        "per_layer": {"character": claimed, "background": "plates, not drawings (see backgrounds node)",
                      "fx": "on threes (see fx node)"},
        "rule": "REAL DRAWINGS law §2: a drawing counts only when the line art itself is a different drawing — rigid-piece slides, nudges, filter flicker do not count",
    }}

def cleanup(s: CutState):
    # Shiage (ink/paint), stage 6 — cleanup/inking of the genga + douga
    # before color. Audit §11: no cleanup pass, no inking standard existed.
    return {"shiage": (
        f"[{s['cut_id']}] cleanup/inking REQUIRED: line cleanup, gap closing for fills, "
        f"drawn outline follows the anatomy (Piece Standard — geometric mask cuts FAIL). "
        f"Status: no cleaned drawing exists for this cut yet — handoff recorded, not a finished pass.")}

def coloring(s: CutState):
    # Shiage color: cel shading per settei. Audit §4/§12: no hex palette
    # file exists — color codes live inside settei images, not as checkable
    # values. This node records that gap instead of inventing a palette.
    return {"coloring": (
        f"[{s['cut_id']}] coloring: cel shading per the character settei color/shadow key; "
        f"skin-tone lock + body fidelity enforced per drawing. OPEN GAP (audit §4/§12): "
        f"no hex palette file exists in the repo — colors are locked in settei images, not checkable values. "
        f"Standard: docs/production/COLOR-AND-BACKGROUND-STANDARDS.md.")}

def backgrounds(s: CutState):
    # Audit §6: zero background plates existed. Plates are fg/mid/bg layers
    # with overscan for multiplane parallax + slow real camera drift.
    return {"backgrounds": (
        f"[{s['cut_id']}] background plates REQUIRED: foreground / midground / background layers, "
        f"painted wider than frame (overscan) for parallax + camera drift. First location: Tammy's room "
        f"(diary space — pink, ribbons, plush shelf). Template: "
        f"production/agent-studio/templates/background-art-brief-template.md. "
        f"Status: no plate exists for this cut yet — handoff recorded, not a finished plate.")}

def compositing(s: CutState):
    # Stage 7: multiplane, effects, camera moves — 24 fps. Delivery per
    # PRODUCTION-PLAN.md: MP4 + contact sheet of all character drawings +
    # the drawing-count card.
    dc = s.get("drawing_count") or {}
    return {"composite": (
        f"[{s['cut_id']}] composite at 24 fps ({dc.get('duration_sec', 4)} s = "
        f"{int(float(dc.get('duration_sec', 4)) * 24)} frames): character + bg plates + FX layers, "
        f"camera moves (camera moves, drawings don't slide). Deliver MP4 + contact sheet of all "
        f"character drawings + drawing-count card. Status: no composite exists for this cut yet.")}

def fx(s: CutState):
    # Audit §14: no FX asset existed. Sparkle/petal grammar from
    # docs/research/COVER-DESIGN-NEGATIVE-SPACE-2026-11-10.md; Quezada's
    # Stand light-bodies are character, not effects added later (CAST.md).
    return {"fx": (
        f"[{s['cut_id']}] FX layer: sparkle/petal on threes + one soft light sweep "
        f"(diary language — sparkles/petals as emotion, one diagonal near the color lead). "
        f"Quezada Stand light-bodies (blue calm / red intense) are part of the character, "
        f"not an FX add-on. Status: no FX layer exists for this cut yet.")}

def sound_voiceover(s: CutState):
    # Sound/voiceover node — FEEDS the voice-weights system, never replaces it.
    # Clips are built SILENT; voices/SFX/music are laid in post
    # (PRODUCTION-PLAN.md, ANIME-PRODUCTION-STANDARDS.md stage 8).
    # One row per character in the cut: line + VOX voice-profile slot +
    # prosody/emotion direction + sample status. Rendering is owned by
    # production/agent-studio/voices/voiceover.py (Chatterbox); this node
    # never renders audio and never claims a voice is fitted.
    rows = []
    for cid in s.get("characters", []):
        prof = load_voice_profile(cid)
        if prof is None:
            rows.append({"character": cid, "line": "(from script — no line text in this run)",
                         "voice_profile": "MISSING — no profile in voices/voice_profiles.json",
                         "prosody": None, "sample_status": "blocked — no profile",
                         "owner_sample_verdict": "not heard"})
            continue
        prosody = dict(prof.get("prosody") or {})
        form = (s.get("owner_order") or "").lower()
        preset = None
        presets = prof.get("form_presets") or {}
        for form_id in presets:
            if form_id.replace("_", " ") in form or form_id in form:
                preset = form_id
                prosody.update({k: v for k, v in presets[form_id].items()
                                if k in ("exaggeration", "cfg_weight")})
        ref = (prof.get("reference") or {}).get("status", "missing")
        rows.append({"character": cid,
                     "line": prof.get("proof_line", "(from script — no line text in this run)"),
                     "voice_profile": prof.get("id"),
                     "voice_profile_file": "production/agent-studio/voices/voice_profiles.json",
                     "form_preset": preset,
                     "prosody": {"exaggeration": prosody.get("exaggeration"),
                                 "cfg_weight": prosody.get("cfg_weight"),
                                 "variant": prosody.get("variant", "original")},
                     "reference_clip_status": ref,
                     "sample_status": ("profile-only — reference clip missing; no render until the "
                                        "voice-weights lane delivers a reference + the owner hears a sample"
                                        if ref == "missing" else "ready to queue in render-queue.json"),
                     "owner_sample_verdict": "not heard — owner gates each voice by hearing samples",
                     "render_entry": "production/agent-studio/voices/voiceover.py --character "
                                     f"{cid} (rendered by the voice-weights lane, not this graph)"})
    return {"sound": {
        "voiceover_sheet_rows": rows,
        "voiceover_sheet_template": "production/agent-studio/templates/voiceover-sheet-template.md",
        "system": "docs/production/VOICE-WEIGHTS-SYSTEM.md (Chatterbox; weights registry production/agent-studio/voices/weights_registry.json)",
        "rule": "Clips are built SILENT; voices/SFX/music laid in post. No voice is 'fitted' until the owner hears a sample and says so.",
    }}

def edit_post(s: CutState):
    # Post: grade, sound, conform (ANIME-PRODUCTION-STANDARDS.md stage 8).
    # Delivery shape per PRODUCTION-PLAN.md: MP4 + contact sheet + drawing-count card.
    # OPEN GAP (audit §18): no resolution, aspect-ratio, codec, or bitrate
    # standard exists anywhere in the repo — recorded here, NOT invented.
    return {"edit_post": (
        f"[{s['cut_id']}] edit/post: grade (diary-bright pastel vs Ito dark pole per cut), "
        f"sound mix (VO + SFX + music laid in post), conform. Delivery: MP4 + contact sheet + "
        f"drawing-count card, 24 fps. OPEN GAP (audit §18): no resolution / aspect-ratio / codec / "
        f"bitrate standard exists in the repo — do not ship a delivery spec until the owner sets one. "
        f"Checklist: production/agent-studio/templates/post-production-checklist-template.md.")}

def qa(s: CutState):
    checks = {}
    for cid in s.get("characters", []):
        spec = load_spec(cid) or {}
        checks[cid] = {
            "skin_lock": spec.get("skinLock", "MISSING"),
            "anchors_to_check": len(spec.get("anchors", [])),
            "likeness_gate_against": (spec.get("forefrontLikeness") or ["MISSING"])[0],
        }
    dc = s.get("drawing_count") or {}
    expected = dc.get("expected_character_drawings")
    claimed = dc.get("claimed_character_drawings")
    if expected is None:
        count_check = "not run — inbetween node did not record a drawing count"
    elif claimed == 0:
        count_check = (f"NO DRAWINGS CLAIMED YET (expected {expected} on {dc.get('rate')} for "
                       f"{dc.get('duration_sec')} s) — count check defers to the cut's DIFF-REPORT.md "
                       f"once drawings exist; transform-only pairs FAIL per REAL DRAWINGS law §2")
    elif claimed < expected:
        count_check = (f"SHORT: claimed {claimed} < expected {expected} on {dc.get('rate')} — "
                       f"under-drawn cut, FAIL unless the timesheet justifies holds")
    else:
        count_check = f"claimed {claimed} >= expected {expected} on {dc.get('rate')} — count gate holds, DIFF-REPORT.md still required per pair"
    return {"qa": {
        "per_character": checks,
        "extraction_standard": "clean extraction only — segmentation + component cleanup + parent eye-check; rectangle crops carrying sheet words/boxes/paper FAIL",
        "drawing_count_check": count_check,
        "verdict": "PASS-TO-OWNER (automated pre-checks recorded; the likeness/skin verdict itself is made by eye against the forefront likeness, then by the owner)",
    }}

def owner_gate(s: CutState):
    # HUMAN-IN-THE-LOOP: execution pauses here until the owner answers.
    verdict = interrupt({
        "gate": "OWNER GATE",
        "cut_id": s.get("cut_id"),
        "part": s.get("part"),
        "qa": s.get("qa", {}),
        "instruction": "Nothing ships without the owner's verdict. Resume with Command(resume='approve' | 'reject').",
    })
    return {"owner_verdict": verdict, "status": "owner approved" if verdict == "approve" else "owner rejected"}

def cast_log(s: CutState):
    if s.get("owner_verdict") != "approve":
        return {"cast_log_entry": "", "status": "closed — rejected at owner gate; nothing logged as shipped"}
    dc = s.get("drawing_count") or {}
    entry = (f"## {s['cut_id']} ({s.get('part', 'EP1-P1')}) — pipeline run: intake -> series composition -> script "
             f"-> manga storyboard -> art via {s.get('art_route','?')} -> layout -> genga -> douga "
             f"({dc.get('claimed_character_drawings', '?')}/{dc.get('expected_character_drawings', '?')} drawings on {dc.get('rate', '?')}) "
             f"-> shiage -> coloring -> backgrounds -> composite -> FX -> sound/voiceover -> edit/post "
             f"-> QA pass-to-owner -> OWNER APPROVED -> logged. Assets: {', '.join(s.get('art_assets', []))}")
    return {"cast_log_entry": entry, "status": "shipped + logged (CAST.md append is the landing step)"}

STAGE_ORDER = ["intake", "series_composition", "script", "manga_storyboard",
               "art_route", "layout", "key_animation", "inbetween", "cleanup",
               "coloring", "backgrounds", "compositing", "fx", "sound_voiceover",
               "edit_post", "qa", "owner_gate", "cast_log"]

def build():
    g = StateGraph(CutState)
    for name, fn in [("intake", intake), ("series_composition", series_composition),
                     ("script", script), ("manga_storyboard", manga_storyboard),
                     ("art_route", art_route), ("layout", layout),
                     ("key_animation", key_animation), ("inbetween", inbetween),
                     ("cleanup", cleanup), ("coloring", coloring),
                     ("backgrounds", backgrounds), ("compositing", compositing),
                     ("fx", fx), ("sound_voiceover", sound_voiceover),
                     ("edit_post", edit_post), ("qa", qa),
                     ("owner_gate", owner_gate), ("cast_log", cast_log)]:
        g.add_node(name, fn)
    g.add_edge(START, STAGE_ORDER[0])
    for a, b in zip(STAGE_ORDER, STAGE_ORDER[1:]):
        g.add_edge(a, b)
    g.add_edge(STAGE_ORDER[-1], END)
    return g.compile(checkpointer=InMemorySaver())

APP = build()

if __name__ == "__main__":
    out = APP.invoke({"cut_id": "cut-demo", "part": "EP1-P1", "duration_sec": 4,
                      "owner_order": "demo order", "characters": ["tammy"]},
                     config={"configurable": {"thread_id": "demo"}})
    print(out.get("__interrupt__", out.get("status")))
