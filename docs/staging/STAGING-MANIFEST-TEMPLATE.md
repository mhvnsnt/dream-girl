# Staging Manifest Template

> **Source:** the staging-manifest schema of the Mochiichao staging vault
> (`mhvnsnt/mochiichao-staging-vault`), adopted verbatim for Dream Girl.
> **What this closes:** Dream Girl had no formal staging-manifest format.
> This template is the format. One `MANIFEST.json` per staged pile, at the
> pile root.

## 1. The vault schema (verbatim — do not change these keys)

Top-level keys — exactly three in the vault, in every pile manifest:

```json
{
  "prefix": "<pile folder name>",
  "source_root": "<absolute local path the pile was staged FROM>",
  "files": {
    "<path relative to pile root>": {
      "size": 12345,
      "sha256": "<64-hex SHA-256 of the whole file>",
      "parts": null
    }
  }
}
```

| Key | Meaning | Rules |
|---|---|---|
| `prefix` | Pile folder name, e.g. `"tammy-sheets-v4"` | The pile's folder name, no slashes. Part paths in `parts` are prefixed with it (see §3). |
| `source_root` | Absolute local path the pile was staged FROM, e.g. `"/home/hatch/workspace/tammy-sheets-v4"` | Provenance only — **not** a restore path. The pile may no longer live there. Never treat it as a location to write to. |
| `files` | Integrity inventory, one entry per file in the pile | Keys are paths **relative to the pile root**, using `/` separators (e.g. `masters/dream-girl-ep01-master.mp4`, `sheets/tammy-sheet-v4.png`). Every file in the pile appears exactly once. |
| `files[].size` | File size in bytes (integer) | Measured live at staging time. |
| `files[].sha256` | SHA-256 of the whole file (64 hex, lowercase) | The whole file, not the parts. For split files this is the hash of the reassembled file. |
| `files[].parts` | `null` for whole files; an ordered array of part tuples for split files | See §3. `null`, never omitted, never `[]`. |

### The vault's own example, verbatim (smallest complete manifest)

`grok-fix/MANIFEST.json` from the Mochiichao staging vault (1,452 B, 9 files,
all whole — every `parts` is `null`):

```json
{
 "prefix": "grok-fix",
 "source_root": "/home/hatch/workspace/grok-fix",
 "files": {
  "EP01-V3-005-composite-startframe.png": {"size": 1180968, "sha256": "03bc5e6b1125b8de79b6bd71974d53c955291c164d7ef67a6b51931258bee770", "parts": null},
  "EP01-V3-005-flow-walk.mp4": {"size": 3948326, "sha256": "29265149dc89e1e5699a3d793c321677b1ac0c6cee10985a56205cab739d28a0", "parts": null},
  "cutouts/dorowani_front.png": {"size": 123418, "sha256": "a255fbb00af9c0eda45fb28aee1251302968d88f4b89f19f84b173f93b536cbf", "parts": null},
  "cutouts/kittember_front.png": {"size": 57577, "sha256": "f5b3e39f8752534bafcf7de4d9cb5babab9b3899a10cf92c45f8e5aff6f39430", "parts": null},
  "frames/f_0.png": {"size": 1104002, "sha256": "5759776906389eb8d619293f8616170515985785c897b71ce30a22d01daba1c7", "parts": null},
  "frames/f_2.png": {"size": 1214211, "sha256": "4c51522c7238cff61d03ac13683eaa73d7983242f6ca570fc1fbbb3af1885795", "parts": null},
  "frames/f_4.png": {"size": 1260256, "sha256": "05f2ff43c052132db4bba713f64e6fa1cd9be4b8a9590dcf5635c2cc4f140078", "parts": null},
  "frames/f_6.png": {"size": 1243488, "sha256": "d58c810a2dfa0fa73a495833c107dd5e417077135acd034f61f9b57bd0187020", "parts": null},
  "frames/f_7.8.png": {"size": 1231926, "sha256": "5c1643fadf7f6153e3095231c0da84b207f94f5a936b5a7041b73f91d84e8339", "parts": null}
 }
}
```

The grok-fix manifest above is reproduced here as the **shape reference**.
Dream Girl piles use Dream Girl names, paths, sizes and hashes — never
Mochiichao pile names or content. See `examples/MANIFEST.example.json` for
a Dream Girl example (values marked EXAMPLE).

## 2. Added fields (Dream Girl additions — the vault lacks these)

The vault manifest is purely an integrity inventory: no timestamp, no staging
commit, no rollups, no verification status. Dream Girl adds five fields so
the manifest is also a workflow record. The vault's three core keys are
unchanged, so tooling stays compatible with vault manifests.

```json
{
  "prefix": "<pile folder name>",
  "source_root": "<absolute local path the pile was staged FROM>",
  "generated": "2026-11-12",
  "staged_commit": "<40-hex git commit SHA, or null until staged>",
  "total_files": 123,
  "total_bytes": 123456789,
  "verified": {
    "status": "not-verified",
    "date": null,
    "method": null
  },
  "files": { "...": { "size": 0, "sha256": "...", "parts": null } }
}
```

| Field | Meaning | Rules |
|---|---|---|
| `generated` | ISO date the manifest was generated (`YYYY-MM-DD`) | Set by `stage-pile.py` at generation time. Date only, no time. |
| `staged_commit` | SHA of the commit that staged this pile | `null` until the pile is committed; filled in (by hand or by a later tool run) once the staging commit exists. A manifest whose `staged_commit` is `null` has not been staged yet. |
| `total_files` | Number of entries in `files` | Must equal `len(files)`. Computed by `stage-pile.py`; a mismatch is a corrupt manifest. |
| `total_bytes` | Sum of `files[].size` over all files | Must equal the sum. Computed by `stage-pile.py`; a mismatch is a corrupt manifest. The staging commit message carries the same pair: `Stage <pile> (<N> files, <B> bytes)`. |
| `verified.status` | `"not-verified"` \| `"verified"` \| `"failed"` | Starts `"not-verified"`. Set to `"verified"` only after `verify-pile.py` passes on the pulled-back pile; `"failed"` if it fails. |
| `verified.date` | ISO date verification was run, or `null` | Set when `verify-pile.py` runs. |
| `verified.method` | How verification was done, or `null` | E.g. `"verify-pile.py pull-back from GitHub"`, `"verify-pile.py pull-back from TeraBox download-back"`. Free text, but always name the tool and the store. |

`verified` is a record of the last verification run, updated in place.
It is not a promise — a manifest that says `"verified"` without a matching
pull-back receipt in `STAGING-REGISTRY.md` is not verified.

## 3. Split files — the `parts` array

For a split file, `parts` is an ordered array of per-part 4-tuples:

```
[ "<repo-relative part path>", "<40-hex SHA-1>", <part size in bytes>, "<64-hex SHA-256>" ]
```

- Field 1: part path, **repo-relative including the pile prefix**,
  e.g. `"example-pile/masters/dream-girl-ep01-master.mp4.split/part-0000"`.
  (Note the asymmetry, inherited from the vault: `files` keys are relative
  to the pile root, but part paths carry the prefix.)
- Field 2: 40-hex SHA-1. **Dream Girl definition: the plain SHA-1 of the
  part file's bytes**, as computed by `stage-pile.py`. The vault's own
  40-hex field is *presumed* to be the git blob SHA-1 (format-consistent,
  never proven) — Dream Girl does **not** rely on that reading.
  Verification checks size + SHA-256 per part; the SHA-1 is recorded for
  completeness and checked only with `verify-pile.py --check-sha1`.
- Field 3: part size in bytes (33,554,432 for full parts, the remainder for
  the last part).
- Field 4: part SHA-256 (64 hex) — the field verification actually trusts.

Full split-part rules live in `SPLIT-PART-CONVENTION.md`. Worked example
(one whole file + one 3-part split file, Dream Girl values marked EXAMPLE):
`examples/MANIFEST.example.json`.

## 4. Optional fields (only where they apply)

| Field | Where it goes | When to use it |
|---|---|---|
| `licence` | Per-file entry, alongside `size`/`sha256`/`parts` | Third-party or teardown-derived piles only, where licence matters. Dream Girl's own show art does not need it. |
| `disposition` | Per-file entry | Same scope as `licence`: `ship-clean` / `eval-only` / `refused`. Do not invent dispositions for original art. |

Optional fields are never required. A manifest without them is complete.

## 5. Rules

1. One `MANIFEST.json` per staged pile, at the pile root. Sub-piles get
   their own manifest at their own root.
2. The three vault core keys (`prefix`, `source_root`, `files`) are never
   renamed, reordered in meaning, or dropped. Added fields go after them.
3. `files` covers **every** file in the pile except the manifest itself and
   the derived `.split/` part files (the parts are recorded inside the
   split file's `parts` array, not as top-level entries).
4. The manifest is generated by `tools/stage-pile.py`, never hand-written.
   Hand edits invalidate it — regenerate instead.
5. `total_files` / `total_bytes` must match the `files` map; `verified`
   must match the last real verification run.
6. The manifest travels with the pile: same commit (GitHub) or same folder
   (TeraBox) as the files it inventories. A pile without its manifest is
   an unverifiable pile.
