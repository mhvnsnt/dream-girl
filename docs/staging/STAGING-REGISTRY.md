# Staging Registry

> **This file MUST exist in the same commit as the staging template.**
> The Mochiichao staging vault's root README references a
> `STAGING-REGISTRY.md` that **does not exist** — in the repo or on local
> disk — so the vault's cross-pile registry is a dangling reference and its
> piles were never recorded in one place. Dream Girl does not repeat that
> defect: this registry lives **in the repo**, at
> `docs/staging/STAGING-REGISTRY.md`, and it is updated **in the same
> commit as any pile it records**.

## Rule

Every staged pile gets exactly one row here, added in the **same commit**
that stages the pile. A pile with no registry row is not a staged pile —
it is an unrecorded pile, and it does not count toward the ONE-STORE RULE
until its row exists with a verification entry.

## Registry

| Pile | Manifest | Files | Bytes | Store | Staged commit | Verified (date + method) | Local cleared (date + disk-cleanup-log entry) |
|---|---|---:|---:|---|---|---|---|
| *(none yet)* | | | | | | | |

## Columns

| Column | Meaning |
|---|---|
| Pile | Pile folder name (`prefix` in the manifest). |
| Manifest | Path to the pile's `MANIFEST.json` in the repo, or its TeraBox folder path. |
| Files / Bytes | Must match the manifest's `total_files` / `total_bytes` and the staging commit message `Stage <pile> (<N> files, <B> bytes)`. |
| Store | Where the pile lives: GitHub path (vault-style area or repo path), Release tag, and/or TeraBox folder (`Dream-Girl-Staging/<pile>/`). Name every store that holds it. |
| Staged commit | SHA of the commit that staged the pile; must match the manifest's `staged_commit` once filled in. |
| Verified (date + method) | Date + method of the last passing `verify-pile.py` pull-back run, e.g. `2026-11-12, verify-pile.py pull-back from GitHub`. Empty until a pull-back actually passes. A manifest that says `verified` without a row entry here is not verified. |
| Local cleared | Date the local pile was cleared from disk + the `~/workspace/agent-ops/disk-cleanup-log.md` entry that records it. Empty until cleared. Clearing follows the ONE-STORE RULE only (see `STAGING-WORKFLOW.md`): 100% hash-verified on GitHub OR TeraBox + pull-back proven + logged. Never cleared on staging alone. |
