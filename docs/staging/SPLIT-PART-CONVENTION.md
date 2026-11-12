# Split-Part Convention

> **Source:** the split-part convention observed in the Mochiichao staging
> vault (`mhvnsnt/mochiichao-staging-vault`), adopted for Dream Girl.
> **Purpose:** store oversize files in git (where every blob must stay well
> under GitHub's 100 MB file limit) by splitting them into small parts that
> are themselves git blobs. Dream Girl already uses GitHub Releases for
> oversize assets — this convention covers any oversize pile staged into
> git instead, and the manifest + split format works for both stores.

## 1. Part size

- **32 MiB exactly: 33,554,432 bytes per full part.** Every full part in
  the vault is exactly this size; only the final part of a file is smaller
  (the remainder).
- Keep 32 MiB. It keeps every blob well under the 100 MB limit with
  headroom, and it matches the vault's proven sizing.

## 2. Naming + numbering

- A split file `<relpath>` gets a sibling directory named
  `<relpath>.split/` — the original filename plus the `.split` suffix.
  Example: `masters/dream-girl-ep01-master.mp4` →
  `masters/dream-girl-ep01-master.mp4.split/`
- Inside it, parts are named `part-NNNN` with **zero-padded 4-digit
  sequential numbers starting at 0000**: `part-0000`, `part-0001`, ….
- The `.split/` directory holds **only** the part files. No header, no
  index file, no README inside it. Ordering comes from the zero-padded
  filenames plus the manifest's ordered `parts` array.
- The original whole file **stays in the pile** alongside its `.split/`
  directory while staging is in progress (staging is upload-only; nothing
  is deleted by staging). The manifest records both the whole-file hash
  and the per-part hashes, so the stored parts alone are sufficient to
  rebuild the file.

## 3. Which files get split — the threshold

- **Split threshold: likely 50 MB, UNPROVEN — bounded (24.6 MB, 52.7 MB]
  by the vault's data. Do NOT state a precise threshold as fact.**
- The evidence: the smallest split file in the vault is 52,729,117 B and
  the largest unsplit file is 24,576,078 B, so the vault's threshold lies
  somewhere in (24.6 MB, 52.7 MB]. 50 MB is consistent with that band,
  but no file in the band exists in the vault to pin it down, and no vault
  document states it.
- **Dream Girl rule:** `stage-pile.py` splits files **over 50,000,000
  bytes** (50 MB decimal) by default. The number is explicit, recorded
  here, and overridable with `--split-threshold`. If the vault's real
  threshold is ever proven different, update this doc and the tool default
  together — never one without the other.
- Files at or under the threshold are stored whole (`parts: null`).

### Vault split-file inventory (evidence for the bound — Mochiichao files, shown for the numbers only)

17 split files across the whole vault, in 3 manifests: 10 in `ep01-finish`
(largest 1,658,880,102 B → 50 parts), 2 in `kaggle-harvest-loras`
(456,488,296 B → 14 parts), 5 in `browser-downloads` (52.7–56.3 MB → 2
parts each). Part-count math: 1,658,880,102 / 33,554,432 = 49.43 → 50 parts;
189,596,484 / 33,554,432 = 5.65 → 6 parts.

## 4. The per-part 4-tuple

Each entry in a split file's `parts` array is a 4-element array, in order:

```
[ "<repo-relative part path>", "<40-hex SHA-1>", <part size in bytes>, "<64-hex SHA-256>" ]
```

| Field | Meaning |
|---|---|
| 1. Part path | Repo-relative, **including the pile prefix**: `"<prefix>/<relpath>.split/part-NNNN"`. Example: `"example-pile/masters/dream-girl-ep01-master-example.mp4.split/part-0000"`. |
| 2. SHA-1 | 40-hex. **Dream Girl definition: plain SHA-1 of the part file's bytes** (what `stage-pile.py` writes). The vault's 40-hex field is *presumed* to be the git blob SHA-1 — format-consistent, never proven (vault-study §8). Dream Girl does not depend on that reading, and verification does not trust this field (see §5). |
| 3. Part size | Bytes. 33,554,432 for full parts, the remainder for the last part. |
| 4. Part SHA-256 | 64-hex SHA-256 of the part file's bytes. **This is the field verification trusts**, together with the size. |

Worked example (3-part file, Dream Girl example values, marked EXAMPLE):

```json
"masters/dream-girl-ep01-master-example.mp4": {
  "size": 100663296,
  "sha256": "df0a90a0ac21e8413e387b0cebfda60a04a5a5eee4dfae7c28df38f04fc55148",
  "parts": [
    ["example-pile/masters/dream-girl-ep01-master-example.mp4.split/part-0000",
     "4cd448b4d4b48661fcccf9b54f8c2cdd1067b5f0",
     33554432,
     "fbe0c24d57cf38dfc170f9ef2fa626e5c09eb291f3ea76df802000232f4ff6c9"],
    ["example-pile/masters/dream-girl-ep01-master-example.mp4.split/part-0001",
     "e14db48b8eee3a841d8d3257a0a50288882795f7",
     33554432,
     "95472e806e1816b6f7409a96457c212141b3e5ec95e9fd7399a5e71f78ba54e7"],
    ["example-pile/masters/dream-girl-ep01-master-example.mp4.split/part-0002",
     "856caf1e5c18dc53d8185949bb68ce2337c72995",
     33554432,
     "10acd62da0bd73b07fbf2ddac9d4dde9715a964c22cd2fd9a85ef98c6cb634a3"]
  ]
}
```

## 5. Reassembly

Plain concatenation in numeric order. No header, no tool required:

```sh
cat masters/dream-girl-ep01-master.mp4.split/part-* > masters/dream-girl-ep01-master.mp4
```

The shell glob `part-*` expands in numeric order because the names are
zero-padded. `verify-pile.py` does the same concatenation (streaming, in
order) when it checks a split file, and can write the reassembled file out
with `--output-dir`.

## 6. Two-level verification

Verification is two-level, in this order — `verify-pile.py` implements it:

1. **Per-part:** for each part tuple, check the part file exists, its size
   matches field 3, and its SHA-256 matches field 4. (SHA-1, field 2, is
   checked only with `--check-sha1`.)
2. **Whole-file:** after reassembly (streaming concatenation in numeric
   order), check the total size matches the file's `size` and the SHA-256
   matches the file's `sha256`.

For unsplit files: size + SHA-256 directly against the manifest entry.
A file passes only if **both** levels pass (split files) or the direct
check passes (whole files). Any mismatch fails the file, fails the pile,
and `verify-pile.py` exits non-zero.

## 7. Rules

1. Part size is 32 MiB (33,554,432 B). Do not change it per pile.
2. Part names are `part-NNNN` from `0000`, zero-padded, sequential, no gaps.
3. Nothing but part files lives inside a `.split/` directory.
4. The split threshold is 50,000,000 B by default and is recorded here as
   "likely 50 MB, UNPROVEN — bounded (24.6 MB, 52.7 MB]". Never report a
   precise vault threshold as fact.
5. The manifest's `parts` array is the authority on part order and hashes.
   Filename order agrees with it; if they ever disagree, the manifest wins
   and the pile fails verification.
