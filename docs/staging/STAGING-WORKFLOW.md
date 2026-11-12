# Staging Workflow

> How Dream Girl piles move **in** (local disk → GitHub and/or TeraBox)
> and **out** (store → local disk, verified). The mechanism is the vault
> method (manifest + split parts + verify tools, `docs/staging/`); the
> governing rule is Dream Girl's **ONE-STORE RULE**.

## 0. The governing rule — ONE-STORE RULE

**Nothing is cleared from local disk until it is 100% hash-verified on
GitHub OR TeraBox + pull-back proven + logged to
`~/workspace/agent-ops/disk-cleanup-log.md`.**

- "100% hash-verified" means every file's size + SHA-256 matches the
  pile's `MANIFEST.json` (per-part size + SHA-256, then whole-file size +
  SHA-256 after reassembly, for split files).
- "Pull-back proven" means a real retrieval was performed and
  `tools/verify-pile.py` passed on the pulled-back pile — a remote
  listing alone is not proof.
- "Logged" means a row in `docs/staging/STAGING-REGISTRY.md` with the
  verification date + method, **and** an entry in
  `~/workspace/agent-ops/disk-cleanup-log.md` for the clearing itself.
- Staging alone never clears anything. Upload is upload-only; clearing is
  a separate step with its own receipt, after the owner decision it
  requires.
- The vault method adapts to Dream Girl's repo; it does not replace this
  rule.

## 1. In-procedure (staging a pile)

1. **Inventory the local pile.** Measure live at staging time: file count
   + total bytes. These go in the commit message, the manifest rollups,
   the registry row, and (for a TeraBox leg) the staging record.
2. **Generate the manifest.** Run `tools/stage-pile.py` on the pile:
   `python3 docs/staging/tools/stage-pile.py ~/workspace/<pile>/`
   It walks the pile, SHA-256s every file, splits files over 50 MB into
   32 MiB `part-NNNN` pieces under `<file>.split/`, and writes
   `<pile>/MANIFEST.json` (vault schema + Dream Girl added fields — see
   `STAGING-MANIFEST-TEMPLATE.md`). It prints the commit line:
   `Stage <pile> (<N> files, <B> bytes)`.
3. **Commit the whole pile in one commit** (GitHub leg), message format:
   `Stage <pile> (<N> files, <B> bytes)`. The commit carries the files,
   the `.split/` parts, and the `MANIFEST.json`. Fill the manifest's
   `staged_commit` with the resulting SHA (a follow-up commit that
   touches only that field, or record it in the registry row).
4. **TeraBox leg (if ordered).** Copy
   `TERABOX-STAGING-RECORD-TEMPLATE.md` to the pile's staging record,
   fill it in (owner order quoted, inventory table, 10-largest table,
   route, destination `Dream-Girl-Staging/<pile>/`), and upload via the
   TeraBox web UI in the signed-in browser (no CLI/API tooling exists).
   Follow the record's resume/verify steps.
5. **Register the pile.** Add one row to `docs/staging/STAGING-REGISTRY.md`
   **in the same commit as the pile** — pile, manifest path, files,
   bytes, store(s), staged commit. The registry is never a later
   afterthought: the vault's missing registry is the defect this system
   is built to avoid.
6. **Do NOT delete the local pile.** Staging is upload-only.

## 2. Out-procedure (pull-back / retrieval)

1. **Fetch the pile.** Clone / sparse-checkout the pile folder from
   GitHub, or download the pile folder back from TeraBox. Fetch the
   `MANIFEST.json` with it — a pile without its manifest is unverifiable.
2. **Verify.** Run `tools/verify-pile.py` on the fetched pile:
   `python3 docs/staging/tools/verify-pile.py <pile>/MANIFEST.json <pile>/`
   It checks per-part size + SHA-256, reassembles splits (streaming, in
   order), checks whole-file size + SHA-256, and prints a pull-back
   receipt (`PASS`/`FAIL` per file). Exit 0 = all pass. Use
   `--output-dir <dir>` to write the reassembled split files out, and
   `--receipt <path>` to save the receipt JSON.
3. **Record the result.** On a pass, update the manifest's `verified`
   (`status: verified`, date, method naming the tool and the store) and
   the registry row's Verified column. On a fail, set `verified.status`
   to `failed`, keep the receipt, and re-fetch / re-upload the failed
   files — do not clear, do not ship, do not hand-wave.
4. **Only now** — with a passing pull-back receipt recorded — may the
   local pile be cleared, and only under the ONE-STORE RULE (§0), with
   its own receipt in `~/workspace/agent-ops/disk-cleanup-log.md`.

## 3. The pieces and where they live

| Piece | Path | From |
|---|---|---|
| Manifest template | `docs/staging/STAGING-MANIFEST-TEMPLATE.md` | Vault schema verbatim + Dream Girl added fields |
| JSON example | `docs/staging/examples/MANIFEST.example.json` | Vault grok-fix shape, Dream Girl example values (EXAMPLE) |
| Split-part convention | `docs/staging/SPLIT-PART-CONVENTION.md` | Vault convention; threshold "likely 50 MB, UNPROVEN — bounded (24.6 MB, 52.7 MB]" |
| Staging tool | `docs/staging/tools/stage-pile.py` | New — the vault never wrote this |
| Verification tool | `docs/staging/tools/verify-pile.py` | New — the vault never wrote this |
| Registry (in-repo) | `docs/staging/STAGING-REGISTRY.md` | New — fixes the vault's dangling-reference defect |
| TeraBox record template | `docs/staging/TERABOX-STAGING-RECORD-TEMPLATE.md` | Vault ep01-finish record pattern |
| This workflow | `docs/staging/STAGING-WORKFLOW.md` | New |

## 4. What the vault taught us (do not repeat)

- **No registry, no record.** The vault's `STAGING-REGISTRY.md` is
  referenced by its README and its TeraBox record but exists nowhere.
  Dream Girl's registry lives in the repo and updates in the same commit
  as the pile.
- **No tools, no proof.** The vault has manifests but no generator, no
  verifier, no reassembly script, and no recorded pull-back. Dream Girl
  ships `stage-pile.py` + `verify-pile.py` with the convention, and
  verification is recorded, not assumed.
- **No pinned threshold.** The vault's split threshold is only bounded
  (24.6 MB, 52.7 MB]; Dream Girl states 50 MB explicitly and labels it
  likely-but-unproven.
- **Store everything in git is not the rule.** The vault put ~11 GB of
  blobs in git. Dream Girl already uses Releases for oversize assets —
  the manifest + split convention works for both stores (git parts and
  Release assets), and does not force a migration.
