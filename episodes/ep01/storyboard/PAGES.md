# DREAM GIRL EP1 — STORYBOARD MANGA PAGES

Built from the e-konte (`episodes/ep01/storyboard-e-konte-v1.md`) panel -> page map.
Real panel images where they exist on main (31); labelled placeholders where the
panel has not been drawn yet (26). Reading order: right-to-left, top-to-bottom
(the show's manga identity). Pages are 1200x1800.

## Inventory

| Page | Panels | Exists | Missing |
|---|---|---|---|
| p.01 | P-001, P-002, P-003 | P-001, P-002, P-003 | - |
| p.02 | P-004, P-005, P-006, P-007 | P-004, P-005, P-006, P-007 | - |
| p.03 | P-008, P-009, P-010 | P-008, P-009, P-010 | - |
| p.04 | P-011, P-012, P-013 | P-011, P-012, P-013 | - |
| p.05 | P-014, P-015 | P-014, P-015 | - |
| p.06 | P-016, P-017, P-018 | P-016 | P-017, P-018 |
| p.07 | P-019, P-020, P-021 | - | P-019, P-020, P-021 |
| p.08 | P-022, P-023, P-024 | - | P-022, P-023, P-024 |
| p.09 | P-025, P-026, P-027 | - | P-025, P-026, P-027 |
| p.10 | P-028, P-029, P-030 | - | P-028, P-029, P-030 |
| p.11 | P-031, P-032, P-033 | - | P-031, P-032, P-033 |
| p.12 | P-034, P-035, P-036 | - | P-034, P-035, P-036 |
| p.13 | P-037, P-038, P-039 | P-039 | P-037, P-038 |
| p.14 | P-040, P-041, P-042 | P-041, P-042 | P-040 |
| p.15 | P-043, P-044, P-045 | P-043, P-044 | P-045 |
| p.16 | P-046, P-047 | - | P-046, P-047 |
| p.17 | P-048, P-049, P-050 | P-048, P-049, P-050 | - |
| p.18 | P-051, P-052, P-053 | P-051, P-052, P-053 | - |
| p.19 | P-054, P-055, P-056 | P-054, P-055, P-056 | - |
| p.20 | P-056, P-057 | P-056, P-057 | - |

## Totals

- 20 pages, 57 panel slots (P-056 spans p.19 panel 3 + p.20 panel 1, so 58 slots / 57 panels).
- 31 panels exist on main; 26 are placeholders (Act 1 P-017–P-033, Act 2 P-034–P-038, P-040, P-045–P-047).
- Complete pages (all panels exist): p.01–p.05, p.17–p.20.
- Partial pages: p.06, p.13, p.14, p.15.
- Empty pages (all placeholders): p.07–p.12, p.16.

## Method

PIL composite of the existing panel JPGs into page slots (assembly only, no
painting/grafting). Each panel image is fit inside its slot preserving aspect
ratio, centred, with a black border. Missing panels are light-grey placeholders
with the panel number, cut, and the e-konte drawing description.

Source panels: `~/workspace/_storyboard-all-20261111/panels/` (pulled from main).
Build script: `~/workspace/_storyboard-assembly-20261112/build_pages.py`.
