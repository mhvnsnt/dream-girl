# MANIFEST — Chatterbox Nano TTS weights

- **Source dir:** `~/workspace/_dreamgirl-voiceweights-20261111/weights/chatterbox-nano`
- **Store release:** https://github.com/mhvnsnt/clouddog-storage/releases/tag/chatterbox-nano-20261111 (release id 442170406)
- **Piece size:** 256 MiB (268,435,456 B) for files over 256 MiB — same proven `--data-binary` mechanism as the WAI manifest (1 GiB pieces OOM, `-T -` streaming fails).
- **Staged:** 2026-11-11 by the dream-girl disk-stage lane.
- **Local copy:** HELD — the voice-weights lane is actively using these weights locally. Per the owner clarification 14:08 CT, it clears only when that lane confirms it can re-pull from the repo (wired pull-back) or no longer needs it locally.
- **Pull-back:** `docs/models/pullback-chatterbox.sh` (downloads all assets, reassembles the three large files, verifies whole-file sha256s).
- **Naming quirk:** the upload API strips a leading dot, so `.gitattributes` is stored on the release as `default.gitattributes` — the pull-back script renames it back.

## Small files (uploaded whole, 2026-11-11)

| asset | bytes | sha256 |
|---|---|---|
| conds.pt | 106905 | b1852099306fd6a7814eb9d0bd10186caba7249596cc23868f78a0eefbfa5033 |
| ve.safetensors | 134250 | f0921cab452fa278bc25cd23ffd59d36f816d7dc5181dd1bef9751a7fb61f63c |
| README.md | 10773 | 5956fccde9b5438b42e66a59a0a06a7ea1daf22d781ad87bc20ff7ac340562bc |
| tokenizer_config.json | 3878 | bca16a2ac1ddbd78b8d6228f0031884cc74b6ea54b967d6f6d2ebae9ccde23e6 |
| vocab.json | 999186 | f6bd25a65e4e63ca31360e9fb11c7e4f9a391a78385d640acd814092dd6eee4f |
| merges.txt | 456318 | 1ce1664773c50f3e0cc8842619a93edc4624525b728b188a9e0be33b7726adc5 |
| special_tokens_map.json | 470 | 92ba8063bf40aa163eadebbfe0de07c2aebe44cf0d4a9e8726580b0781fd2640 |
| added_tokens.json | 418 | 72e4ab6acb0d9309ac3df4b526ae5fd80a2da5bc5ab7bb02d85096a374f69193 |
| t3_nano_v1.yaml | 8488 | e1aed076644bb64dbd534dedb6b94cb8ff9a1e30b564036d13fa353a729668eb |
| default.gitattributes (= .gitattributes) | 1519 | 11ad7efa24975ee4b0c3c3a38ed18737f0658a5f75a0a96787b576a78a023361 |

## Large files (split into 256 MiB pieces)

### s3gen.safetensors — 1,056,484,620 B, sha256 `2b78103c654207393955e4900aac14a12de8ef25f4b09424f1ef91941f161d4e`

| asset | bytes | sha256 |
|---|---|---|
| s3gen.safetensors.seg01 | 268435456 | 99e17aaf30ee9ce342f1dc2929421637eff9b1b3b89a3e8710af554f33d7c1f0 |
| s3gen.safetensors.seg02 | 268435456 | 0190a9c81107140021a545e7c7b217fe3efcc4c4e5db8ab15556ac037eafd639 |
| s3gen.safetensors.seg03 | 268435456 | 62834a569a01e8ae8bb36dbb09724c9bb95c562bd1a3c0028f1f6b3d16c0c389 |
| s3gen.safetensors.seg04 | 251178252 | 2481716b0bb958e1a60506cebd504df5bd27cad1aa0f1980a914aa9252e79dcc |

### t3_nano_v1.safetensors — 869,899,204 B, sha256 `72b110185087d945dbdf54dee4e333848e1811bdd5fd6cb16ceb8da50006f0c9`

| asset | bytes | sha256 |
|---|---|---|
| t3_nano_v1.safetensors.seg01 | 268435456 | 85d81c5950259c3f9c98bf6aa63beae717b8a2bb8993cdf43c802b88d89f9fc1 |
| t3_nano_v1.safetensors.seg02 | 268435456 | 7fb5671ed5be4dda99e222e091ceedd626df4fbe1b3bfd90eb551f50caf74133 |
| t3_nano_v1.safetensors.seg03 | 268435456 | e526dd9b62672205d2303a35b1346352d5a04fdf64ab74c59bf617b66332fde8 |
| t3_nano_v1.safetensors.seg04 | 64592836 | e1160189b7bfd43f0b7669939ae39f2a29c580f04ab5ec7d738854657b563d22 |

### s3gen_meanflow.safetensors — 1,064,875,036 B, sha256 `d65cb687a2ed581ee6cc297e919ffefa63386944f42364ae13b78a594945514f`

| asset | bytes | sha256 |
|---|---|---|
| s3gen_meanflow.safetensors.seg01 | 268435456 | b3182e89a12ca41846df37b9ee10e9c4333463f2dbf826a6eaa4a83dda27f978 |
| s3gen_meanflow.safetensors.seg02 | 268435456 | a78068c4deea0f525cc4b3383eefd85b777b03eb128199d75107adb0201bcbbc |
| s3gen_meanflow.safetensors.seg03 | 268435456 | e64722bebada9991d8b1c2ace023f25bea804ddbb893d6c93dda74f4bb9f5825 |
| s3gen_meanflow.safetensors.seg04 | 259568668 | 43c8f8a8bd0d2c61657a1ca167300452d4a4591c1164c7717228c3c99d1c6ae6 |
