# <Pile name> — TeraBox staging record

> **Template.** Modelled on the Mochiichao vault's
> `ep01-finish/TERABOX-STAGING-RECORD.md`. Copy this file per pile, fill in
> every section, and store it with the pile's staging record (next to the
> pile's `MANIFEST.json` or in `docs/staging/records/`). One record per
> pile per store leg — a pile staged to both GitHub and TeraBox gets a
> TeraBox record for the TeraBox leg.

Owner order (YYYY-MM-DD): "<quote the owner's order verbatim, with its date>"
This lifts the storage pause for THIS pile only. Every other pile stays
paused and untouched unless its own order says otherwise.

Local pile: `~/workspace/<pile>/` — UPLOAD ONLY. Nothing in the pile is
deleted, moved, or renamed by this staging. Local deletion is a separate
owner decision with its own receipt, under the ONE-STORE RULE (see
`STAGING-WORKFLOW.md`).

## Inventory (measured on this machine, YYYY-MM-DD)

- **Files: <N>**
- **Total bytes: <B>** (~<X> GB / <Y> GiB)
- (If an earlier estimate differs, say so here; the live count taken at
  staging time is the figure of record.)

By top-level directory:

| Directory | Files | Bytes |
|---|---:|---:|
| <dir>/ | 0 | 0 |
| (top-level files) | 0 | 0 |

10 largest files:

| Bytes | Path |
|---:|---|
| 0 | <path> |

Full per-file sha256 manifest (for post-upload verification):
`<pile>/MANIFEST.json` (<N> entries, paths relative to the pile root).
The manifest is the authority — this record's tables are a human-readable
summary of it.

Note: a separate GitHub copy of this same pile, if one exists, is recorded
in `docs/staging/STAGING-REGISTRY.md`. That programme is untouched by
this one; TeraBox is an additional copy under today's order.

## Route and destination

- Route: **TeraBox web UI in the signed-in browser** (account
  fmmg.mars@gmail.com, Google sign-in). No TeraBox CLI/API tooling exists
  on this machine — the browser is the only route.
- Destination: **`Dream-Girl-Staging/<pile>/`** on TeraBox (confirm the
  folder name with the coordinator if an existing Dream Girl staging
  folder already exists — do not invent a second one), mirroring the
  local folder structure exactly.

## Status at this record

- **Arrived on TeraBox: nothing yet — upload not started.**
- (Update this section as the upload proceeds: what has arrived, what is
  still queued, blockers with dates. If the upload must be driven through
  the live browser by another lane, say so here with the exact browser
  task: open TeraBox signed in via the Google account above, create
  `<pile>` inside `Dream-Girl-Staging`, upload `~/workspace/<pile>/`
  with its structure intact.)
- Suggested order: start the upload with the whole folder in one pick so
  the web UI queues everything; if the session must be split, upload the
  irreplaceable finished pieces first (masters / sheets of record), then
  the bulk, then the rest.

## How a later run resumes and verifies

1. Open the remote `Dream-Girl-Staging/<pile>/` listing and compare
   per-folder file counts and sizes against the inventory table above;
   re-upload only what is missing (TeraBox skips or flags exact
   duplicates by name — confirm per file, do not assume).
2. Spot-verify the largest files: remote sizes must equal the manifest's
   `size` for each; for byte-level proof, compare against `MANIFEST.json`
   after a download-back of any file in doubt (or run
   `tools/verify-pile.py` on the downloaded pile — see
   `STAGING-WORKFLOW.md`).
3. When the full remote listing matches <N> files / <B> bytes, update
   this record's Status section with the remote-listing evidence and the
   completion date, and add the verification row to
   `docs/staging/STAGING-REGISTRY.md`. Only then is this pile's TeraBox
   staging done — and even then, the local pile is NOT cleared by this
   programme (any local deletion is a separate owner decision with its
   own receipt, under the ONE-STORE RULE).
