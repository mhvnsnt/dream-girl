# WAI-NSFW-illustrious-SDXL v14.0 — weights (split pieces)

The model weights for the Dream Girl uncensored image pipeline
(`docs/production/UNCENSORED-IMAGE-PIPELINE.md`), stored in the repo in
10 MB split pieces because GitHub rejects any single file over 100 MB.

## The model

- **Model:** WAI-NSFW-illustrious-SDXL, **version 14.0** — an Illustrious-family
  SDXL anime model. This is the exact model the AI Horde pipeline runs
  (Horde model name `WAI-NSFW-illustrious-SDXL`).
- **Source:** HuggingFace repo `mirroring/horde_models`, file
  `waiNSFWIllustrious_v140.safetensors`
  — https://huggingface.co/mirroring/horde_models/resolve/main/waiNSFWIllustrious_v140.safetensors
- **Civitai homepage:** https://civitai.com/models/827184?modelVersionId=1761560
- **Size:** 6,938,040,682 bytes (~6.46 GiB)
- **SHA-256:** `BDB59BAC77D94AE7A55FF893170F9554C3F349E48A1B73C0C17C0B7C6F4D41A2`
  (from the AI Horde model reference — the authoritative record for the model
  Horde serves; reassembly verifies against it)

## The pieces

- **694 pieces**, 10,000,000 bytes each (the last one 8,040,682 bytes):
  `part-0001.safetensors` … `part-0694.safetensors`
- `MANIFEST.json` lists every piece with its byte range, size, per-piece
  SHA-256, and GitHub blob SHA, plus the full-model SHA-256 above.

## How to put it back together

```bash
python3 tools/image-routes/wai_reassemble.py --out ./waiNSFWIllustrious_v140.safetensors
```

The script fetches each piece from the repo, concatenates them in order,
and verifies the reassembled file's SHA-256 against the manifest. If the
SHA does not match, the file is NOT usable — say so plainly, do not use it.
The output is ~6.9 GB, so make sure the disk has room first.

## How the pieces got here

`tools/image-routes/wai_split_upload.py` streams the file from HuggingFace
in 10 MB chunks (HTTP Range requests — the full 7 GB model is never stored
locally) and uploads each chunk as a GitHub git-data API blob, resuming
from the last uploaded chunk. Re-run it to resume an interrupted upload.

## Private use only

These weights are for this private project only. Never into a public repo,
never shared or distributed.
