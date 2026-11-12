# Vendored: finish-gate integration measurers

- Source: `mhvnsnt/finish-gate` (owner's repo), commit `247a41f2bb289ef37529b406c811e59c1aff5875`, `tools/`
- Files: `_common.py`, `integration_grade.py` (PIN-007: edge hardness / outline ink / aliasing of the character
  against the plate's own edges), `shadow_match.py` (PIN-006: contact-shadow area, darkness, softness, colour,
  height response). Unmodified copies.
- Licence: owner's own code, reused in Dream Girl under owner direction t25u/t26u (2026-11-11).
- Wired in: `tools/comp/build_hybrid_shot.py` renders a per-frame character matte pass and writes
  `production/comp/hybrid_shot_template/EP01_<cut>_hybrid_<move>_v002_integration_report.json`.
  Numbers are ADVISORY (owner judges), exactly as in finish-gate.

SHA-256 of the vendored files (`sha256sum -c` from this folder):

```
d929cd2a0a21fea44500afd3191b0bccd2cb29ff993360caf88288bb9b796bbf  _common.py
470f92a6afe142509dd1b021108b6fd0cffc1370e57b2f8329418eafc447a0b0  integration_grade.py
73a80045deae0d5b4e67c8986d46d2e634d3be391be3803d815b8c35b57aba82  shadow_match.py
```
