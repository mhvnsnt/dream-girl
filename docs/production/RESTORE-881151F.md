# Restore of files deleted in `881151f`

**Date:** 2026-11-11 (America/Chicago)
**Branch:** `restore/881151f-designs`
**Restored from:** `881151f^` (parent of muse-agent commit `881151fd58941736ba031453817da6bfce0ae97b`, 2026-11-11 12:21 PM CST)
**Onto:** `main` at `bdccebd` (pulled before this work)

## What happened

Commit `881151f` ("Janae production lane 2026-11-11: 6 wardrobe character sheets...") added Janae wardrobe sheets and, in the same commit, **deleted 398 paths** under `designs/` (426 files changed, 5,535 deletions in the commit stat; 398 of those were deletions). The commit message did not name the deletions. This is the anti-clobber failure mode.

The deleted set included owner-approved character sheets (Tammy V4 sheet of record, Outfit 2 settei, base bodies, wardrobe sheets, Quezada/Ozzie/Montray/Boochie/Terico sheets), cutouts, `cast-showcase-v2`–`v14`, the EP1 cover (`.png` + `.ora`), logo marks, `designs/generated-art/`, `designs/work/`, and the showcase/cover build scripts.

Blobs were still in git history. This restore puts them back on `main` without rewriting history.

## Classification against current `main` (`bdccebd`)

| Class | Count | Action |
|---|---|---|
| Absent on `main` — safe to restore from `881151f^` | **397** | Restored. Full path list: `docs/production/RESTORE-881151F-MANIFEST.txt` |
| Already present on `main` and **byte-identical** to `881151f^` | **1** | Skipped (no overwrite): `designs/tammy-sheet14-gothfishnet-rigsheet-v1.jpg` (re-added earlier by another lane) |
| Present on `main` with **different content** | **0** | No conflicts |
| Blob missing at `881151f^` | **0** | — |

`designs/tammy-sheet14-gothfishnet-rigsheet-v2.jpg` was added later and was **not** in the 398. It was left untouched.

No existing art was overwritten. No history was rewritten. Nothing was deleted in this restore.

## Additional files (not part of the 398)

Four Tammy forefront portraits cited by `production/agent-studio/characters/tammy.json` were never on `main` and were not in the 398. They exist on branch `bootstrap/tammy-phase2` at `562b397`. They were copied onto `main` so the JSON paths resolve:

- `designs/bootstrap-phase2/altroute/crop-blue-1__d45__wai.webp`
- `designs/bootstrap-phase2/altroute/crop-blonde-2023__d45__wai.webp`
- `designs/bootstrap-phase2/altroute/crop-face-source-closeup__d45__wai.webp`
- `designs/bootstrap-phase2/altroute/crop-face-source-closeup__d52__wai.webp`

The rest of `designs/bootstrap-phase2/` (other portraits, inputs, spicy set, README) was **not** copied. That is a later decision, not this restore.

## Character JSON path fixes

`forefrontLikeness` (and one `likenessLanguages` string on FreakyT) in the 8 specs under `production/agent-studio/characters/` were updated to name real files, or to say `MISSING` / `MISSING_FILE` when a cited asset has no filename in repo history.

### Paths that now resolve (restored or already on main, or the 4 bootstrap copies)

- Tammy: V4 sheet of record, Outfit 2 settei, base body of record, plus the 4 bootstrap portraits above
- Janae: `designs/janae-basebody-full-sheet-v1.jpg`, `designs/janae-sheet-profile-v1.jpg`, `designs/generated-art/janae-aw0qP-v6-softjaw.webp`
- Boochie: character sheet v1 + body/outfit sheet v1
- Montray: character sheet v1 + `cast-refs/montray-brooks-fullbody-1.jpg`
- Ozzie: `cast-refs/dion-blackhart-1.jpg` + Dion character sheet v1
- Quezada: character sheet v1 + `cast-refs/quezada-christopher-1.jpg`
- Terico: body/outfit sheet v1 + character sheet v2 (superseded) + work extract `designs/work/showcase-20261110/src/terico-v3.webp`
- FreakyT: existing `cast-refs/tisakorean-*.jpg` were already valid

### Still missing (honest gaps — do not invent files)

- `designs/bootstrap-phase2/janae-portraits/janae-vanenburg-profile__d45__wai.webp` — owner-named forefront likeness of record for Janae. Not in `881151f^`. Not on `bootstrap/tammy-phase2` under that filename (that folder only has `janae-vanenburg-ginger__d45redo{1,2,3}__wai.webp`). Left cited as MISSING. The aw0qP v6 face is an interim existing file, not a replacement of that portrait.
- FreakyT Horde puffcon portraits under `designs/bootstrap-phase2/janae-portraits/` — described in the spec, not in history under those names.
- Montray face close-up v1 and Montray body + outfit sheet v1 — described and (close-up) locked in `docs/CAST.md`; **no filename was ever committed**.
- Dion body + outfit sheet v1 and DEADBEAU corrected study v1 — described and owner-approved in `docs/CAST.md`; **no filename was ever committed**.
- Terico full "sheet v3" — CAST locked it 2026-11-10 11:03 CT, but no full-sheet filename exists in history. The only v3-named file is the showcase work extract above; it is labeled as such in the spec.

`python3 production/agent-studio/validate_characters.py` — 8/8 PASS after these edits.

## How to verify

```sh
# Every restored path matches 881151f^ byte-for-byte
while read -r p; do
  test -n "$p" || continue
  old=$(git rev-parse "881151f^:$p")
  now=$(git rev-parse "HEAD:$p")
  test "$old" = "$now" || echo "MISMATCH $p"
done < docs/production/RESTORE-881151F-MANIFEST.txt
```
