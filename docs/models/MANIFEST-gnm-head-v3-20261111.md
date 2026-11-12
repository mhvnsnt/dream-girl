# MANIFEST — GNM Head v3 weights — gnm-head-v3-20261111

- Release: https://github.com/mhvnsnt/clouddog-storage/releases/tag/gnm-head-v3-20261111
- Source: `~/.cache/wh-gnm/v3_0/gnm_head.npz`
- License: Apache-2.0 (Google GNM Head v3)
- Used by: Dream Girl Janae 3D build (MPFB2 + GNM head fit); Western Heart lanes (WH #1684 gate)

## Files

| file | bytes | sha256 |
|---|---|---|
| gnm_head.npz | 53328601 | 61d78bbfb4ad8e0b38495804a4caef3214d3df00f8c3f68761e63b41ce3747eb |

## Pull-back

```bash
gh release download gnm-head-v3-20261111 --repo mhvnsnt/clouddog-storage \
  --pattern 'gnm_head.npz' --dir ~/.cache/wh-gnm/v3_0 --clobber
sha256sum ~/.cache/wh-gnm/v3_0/gnm_head.npz
# must equal 61d78bbfb4ad8e0b38495804a4caef3214d3df00f8c3f68761e63b41ce3747eb
```

Or run the script in this repo: `docs/models/pullback-gnm.sh [dest-dir]`

## Verification

- PULLBACK-VERIFIED 2026-11-11 ~14:12 CT: streamed the release asset back through
  sha256sum (zero disk writes); hash matches the source file exactly.
- Local copy HELD at `~/.cache/wh-gnm/v3_0/gnm_head.npz` (live use; owner rule 2026-11-11 14:08 CT:
  keep local as long as needed, clear only when staged + pull-back proven AND the consumer
  confirms repo use or no longer needs it locally).
