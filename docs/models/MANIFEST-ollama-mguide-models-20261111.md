# MANIFEST — MGuide Ollama model store

- **Source dir:** `~/workspace/mguide/.runtime/models` (the live Ollama store for the MGuide bundle: `qwen2.5:1.5b`, `nomic-embed-text:latest`, and the Huihui Qwen3.5 4B Abliterated model tagged `mguide-smart`)
- **Store release:** https://github.com/mhvnsnt/clouddog-storage/releases/tag/ollama-mguide-models-20261111 (release id 442172287)
- **Piece size:** 256 MiB (268,435,456 B) for blobs over 256 MiB — same proven `--data-binary` mechanism as the WAI manifest (1 GiB pieces OOM, `-T -` streaming fails).
- **Staged:** 2026-11-11 by the dream-girl disk-stage lane.
- **Local copy:** HELD — this is the live MGuide bundle store; it stays local while the hosted app uses it. Per the owner clarification 14:08 CT, it clears only when the MGuide consumer confirms it can re-pull from the repo (wired pull-back) or no longer needs it locally.
- **Pull-back:** `docs/models/pullback-ollama.sh` (downloads all assets, restores the `blobs/` + `manifests/` + `metadata/` layout, verifies every blob — each blob's filename IS its sha256, so verification is self-checking).
- **Asset naming:** `/` in a store path is `-` in the asset name (e.g. `blobs/sha256-<hex>` → asset `blobs-sha256-<hex>`; `manifests/registry.ollama.ai/library/qwen2.5/1.5b` → asset `manifests-qwen2.5-1.5b`; `metadata/sha256-<hex>.json` → asset `metadata-sha256-<hex>.json`). Split blobs carry a `.segNN` suffix.

## Large blobs (split into 256 MiB pieces)

### blobs/sha256-183715c435899236895da3869489cc30ac241476b4971a20285b1a462818a5b4 — qwen2.5:1.5b weights, 986,048,512 B

| asset | bytes | sha256 |
|---|---|---|
| blobs-sha256-183715c435899236895da3869489cc30ac241476b4971a20285b1a462818a5b4.seg01 | 268435456 | b6629b82516be246b9af52a98b0b045e62aba766e3b8b2ac2a4725904bc128a4 |
| blobs-sha256-183715c435899236895da3869489cc30ac241476b4971a20285b1a462818a5b4.seg02 | 268435456 | 7e3baadb5371fe8ec92814358afb58a4a8a7c1423cab0218f83f547f1973cbac |
| blobs-sha256-183715c435899236895da3869489cc30ac241476b4971a20285b1a462818a5b4.seg03 | 268435456 | a9915b3b71e42b24c1bbdb327ee951a9595fa529e6a1ce93def442d5a67f1525 |
| blobs-sha256-183715c435899236895da3869489cc30ac241476b4971a20285b1a462818a5b4.seg04 | 180742144 | bc62e3c38ca77fa6df46985ac43529851bc4ee74a9a837a21338c0310117ce67 |

### blobs/sha256-970aa74c0a90ef7482477cf803618e776e173c007bf957f635f1015bfcfef0e6 — nomic-embed-text weights, 274,290,656 B

| asset | bytes | sha256 |
|---|---|---|
| blobs-sha256-970aa74c0a90ef7482477cf803618e776e173c007bf957f635f1015bfcfef0e6.seg01 | 268435456 | 8ae73beb8872cc432d7a7f21fdf3b97a94e7f1640a61a7d044229f080329bd10 |
| blobs-sha256-970aa74c0a90ef7482477cf803618e776e173c007bf957f635f1015bfcfef0e6.seg02 | 5855200 | 0fc6e41ea79597803639344fe10320fd5f8b982964da8aac39f4f7775b157660 |

### blobs/sha256-423f10b6ec2d99c3378143d7cd3b80eb4887b3ed92103103ac59173b404f4f7c — Huihui Qwen3.5 4B Abliterated ("mguide-smart") weights, 2,707,514,688 B

| asset | bytes | sha256 |
|---|---|---|
| blobs-sha256-423f10b6ec2d99c3378143d7cd3b80eb4887b3ed92103103ac59173b404f4f7c.seg01 | 268435456 | 69bde86f6d6f85cb5a12bdfef385a61bf121b2bbba8d31a6f7c9c829db951b3d |
| blobs-sha256-423f10b6ec2d99c3378143d7cd3b80eb4887b3ed92103103ac59173b404f4f7c.seg02 | 268435456 | 79f78836ce40a296b4e2e9e4fcac3f6f54b57a6b746f673d20d7c3afdab32830 |
| blobs-sha256-423f10b6ec2d99c3378143d7cd3b80eb4887b3ed92103103ac59173b404f4f7c.seg03 | 268435456 | 52d92e69753f22fce32cc1027a5797efd581f6a973ff8ab95dcaf11318202d9c |
| blobs-sha256-423f10b6ec2d99c3378143d7cd3b80eb4887b3ed92103103ac59173b404f4f7c.seg04 | 268435456 | 742afe9cc49fa9a8a2363e1c1f98655d03775bd166fa47f115f381353031becb |
| blobs-sha256-423f10b6ec2d99c3378143d7cd3b80eb4887b3ed92103103ac59173b404f4f7c.seg05 | 268435456 | a1c0b2f6d157628389bb22e12bdb183051892be160ac0617e83f9f67dd839a98 |
| blobs-sha256-423f10b6ec2d99c3378143d7cd3b80eb4887b3ed92103103ac59173b404f4f7c.seg06 | 268435456 | 7f160cc60b2c95c4c942c6a59d8844eb45207f2394f5dae320fdfba55a9d7602 |
| blobs-sha256-423f10b6ec2d99c3378143d7cd3b80eb4887b3ed92103103ac59173b404f4f7c.seg07 | 268435456 | 723f91eb13a626ad9d2237fce5ec2bd27b865220cd78d1a89752f02e3cb2cbf5 |
| blobs-sha256-423f10b6ec2d99c3378143d7cd3b80eb4887b3ed92103103ac59173b404f4f7c.seg08 | 268435456 | c33f59e544da5ad5259aa17d07217c50daa7f4936a1af1f5ece01f358d695c17 |
| blobs-sha256-423f10b6ec2d99c3378143d7cd3b80eb4887b3ed92103103ac59173b404f4f7c.seg09 | 268435456 | 838c44b9b65a825b80cb2cd4c6f096e66dda3a50ed43134ba4d07fb10ffe33e6 |
| blobs-sha256-423f10b6ec2d99c3378143d7cd3b80eb4887b3ed92103103ac59173b404f4f7c.seg10 | 268435456 | 8530ebfb27b5f316faaaeb5cc3a71154f5c461dd37754126dc31d5b519dae5bc |
| blobs-sha256-423f10b6ec2d99c3378143d7cd3b80eb4887b3ed92103103ac59173b404f4f7c.seg11 | 23160128 | ca0e3b23fc4431d5d26b7e299bdd55dfea1313c66a0daf331834933ce9a27499 |

## Small blobs (uploaded whole; sha256 = filename)

| store path | bytes | sha256 |
|---|---|---|
| blobs/sha256-377ac4d7aeefd5b870c9fccff9a6d4df36901d99fe3277c2f755bc401601ba1c | 487 | 377ac4d7aeefd5b870c9fccff9a6d4df36901d99fe3277c2f755bc401601ba1c |
| blobs/sha256-66b9ea09bd5b7099cbb4fc820f31b575c0366fa439b08245566692c6784e281e | 68 | 66b9ea09bd5b7099cbb4fc820f31b575c0366fa439b08245566692c6784e281e |
| blobs/sha256-eb4402837c7829a690fa845de4d7f3fd842c2adee476d5341da8a46ea9255175 | 1482 | eb4402837c7829a690fa845de4d7f3fd842c2adee476d5341da8a46ea9255175 |
| blobs/sha256-832dd9e00a68dd83b3c3fb9f5588dad7dcf337a0db50f7d9483f310cd292e92e | 11343 | 832dd9e00a68dd83b3c3fb9f5588dad7dcf337a0db50f7d9483f310cd292e92e |
| blobs/sha256-65ec06548149b04c096a120e4a6da9d4017ea809c91734ea5631e89f96ddc57b | 857 | 65ec06548149b04c096a120e4a6da9d4017ea809c91734ea5631e89f96ddc57b |
| blobs/sha256-31df23ea7daa448f9ccdbbcecce6c14689c8552222b80defd3830707c0139d4f | 420 | 31df23ea7daa448f9ccdbbcecce6c14689c8552222b80defd3830707c0139d4f |
| blobs/sha256-c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4 | 11357 | c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4 |
| blobs/sha256-ce4a164fc04605703b485251fe9f1a181688ba0eb6badb80cc6335c0de17ca0d | 17 | ce4a164fc04605703b485251fe9f1a181688ba0eb6badb80cc6335c0de17ca0d |
| blobs/sha256-0a109f422b47e3a30ba2b10eca18548e944e8a23073ee3f3e947efcf3c45e59f | 708 | 0a109f422b47e3a30ba2b10eca18548e944e8a23073ee3f3e947efcf3c45e59f |
| blobs/sha256-4397ca2cd85f65d8d9c3a9f2fec01f2ad67bc8f9668d40a97e0540fde083d323 | 117 | 4397ca2cd85f65d8d9c3a9f2fec01f2ad67bc8f9668d40a97e0540fde083d323 |
| blobs/sha256-07f6fb8c30bd060b9bcd73a55a81f9ff773f248aca0793d7a75ad316cbcd353c | 53 | 07f6fb8c30bd060b9bcd73a55a81f9ff773f248aca0793d7a75ad316cbcd353c |
| blobs/sha256-8748fc393def382653e0d1395fe69c66e86277a0de53d1cc0f54cced71ab8114 | 641 | 8748fc393def382653e0d1395fe69c66e86277a0de53d1cc0f54cced71ab8114 |

## Manifests + metadata (uploaded whole)

| store path | bytes | sha256 |
|---|---|---|
| manifests/registry.ollama.ai/library/qwen2.5/1.5b | 1020 | f2b0a490f661d58f20c4b98e5797ecf55e6e96293a88b71e96e7cc389f658f7e |
| manifests/registry.ollama.ai/library/nomic-embed-text/latest | 871 | 8688dbc0926c1dfdc1b8b7489034e1fedb06f6ac66472dd2d7f0ed6d7d23ba29 |
| metadata/sha256-970aa74c0a90ef7482477cf803618e776e173c007bf957f635f1015bfcfef0e6.json | 852 | 8b38cdacc8a2661944c75c6c877a0519ed119dc3fa15db1ab0ee23f92532c43e |
| metadata/sha256-183715c435899236895da3869489cc30ac241476b4971a20285b1a462818a5b4.json | 4143 | d33ff4a79d383d7695217f37c43d236d58fe23ec7bee478e5cbb9d9b6e8a9ba3 |
| metadata/sha256-423f10b6ec2d99c3378143d7cd3b80eb4887b3ed92103103ac59173b404f4f7c.json | 10468 | 10b444cad9347381edeb814bc281521ef120237c461d916c9a1b2e608bbd3d2c |
