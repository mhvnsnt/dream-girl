# MANIFEST — WAI NSFW Illustrious v150 (SDXL checkpoint)

- **Source file:** `~/workspace/_dreamgirl-wardrobe-redo-20261111/models/waiNSFWIllustrious_v150.safetensors`
- **Whole file:** 6,938,040,682 B, sha256 `befc694a296f75e996488ebf9f9db8a1493bd059b6e704b975829e87d5aeb4fa`
- **Store release:** https://github.com/mhvnsnt/clouddog-storage/releases/tag/wai-nsfw-illustrious-v150-20261111 (release id 442159847)
- **Piece size:** 256 MiB (268,435,456 B) — the only proven upload mechanism here is `curl --data-binary` (buffers the body in RAM); 1 GiB pieces OOM, `-T -` streaming fails (empty reply, exit 52). 100 MB `--data-binary` proven 2026-11-11.
- **Staged:** 2026-11-11 by the dream-girl disk-stage lane (owner order 13:58 CT; models-in-pieces order 14:02 CT).
- **Local copy:** HELD — the S7/S6 successor lane is actively using this checkpoint locally. Per the owner clarification 14:08 CT, it clears only when that lane confirms it can re-pull from the repo (wired pull-back) or no longer needs it locally.
- **Pull-back:** `docs/models/pullback-wai.sh` (downloads the 26 pieces, `cat`s them, verifies the whole-file sha256 above).

## Pieces (26)

| asset | bytes | sha256 |
|---|---|---|
| waiNSFWIllustrious_v150.safetensors.seg01 | 268435456 | 9d6d748eb635463313bb15950e64c961d1cb59823fc45ce6bfcccfcebc58b53f |
| waiNSFWIllustrious_v150.safetensors.seg02 | 268435456 | 1200ad7ddc8bc68dcae43366a523bdf7a7d7e9d9e5488e27486b90028f7e0178 |
| waiNSFWIllustrious_v150.safetensors.seg03 | 268435456 | 231d2e6ee17cc226932879bab18d23e9a89d2c9aa80d5e62f724576cdc52467b |
| waiNSFWIllustrious_v150.safetensors.seg04 | 268435456 | 904b2553d9e002790eb24a98b30658f8b9d4d5b51ca979417eac6cea55e41731 |
| waiNSFWIllustrious_v150.safetensors.seg05 | 268435456 | f9f067d52181240872bcb1ec490f1862be1645d70238b75b8211a3b3c86a9c0a |
| waiNSFWIllustrious_v150.safetensors.seg06 | 268435456 | ec0f1ec2306b9c8919db968529da587bc09c17268cb415582ce1cc83a764ce1f |
| waiNSFWIllustrious_v150.safetensors.seg07 | 268435456 | c13ba8e0d2b4843b37ce25d82a0394321a4914c081033f9e03974f2373bfc971 |
| waiNSFWIllustrious_v150.safetensors.seg08 | 268435456 | df18a6d190844f725e81407e5ba641e506b60f2ff157a562b32b03b520d8868f |
| waiNSFWIllustrious_v150.safetensors.seg09 | 268435456 | e790c1a152ed0e5663d7247bc681cddb1dde7459fd8e04f4e47a6f51e4f681eb |
| waiNSFWIllustrious_v150.safetensors.seg10 | 268435456 | b98d3621f58a8687561defab880de1b9599abf9dff8065587645af6166adbf69 |
| waiNSFWIllustrious_v150.safetensors.seg11 | 268435456 | 4263533cb4d8ab0bfd0268f5b9176cf65123bb333f3fde15411fac5c3fcc194d |
| waiNSFWIllustrious_v150.safetensors.seg12 | 268435456 | b1856f6790c667823735cd33ee36f3d9bb74e6a53fcca7c5fd2666910fce5819 |
| waiNSFWIllustrious_v150.safetensors.seg13 | 268435456 | aaea3da4fd0fa94bd7fe54eb975f250d14cb76d97b340041f2613c8185601381 |
| waiNSFWIllustrious_v150.safetensors.seg14 | 268435456 | 89514073211f92325d90748b8c132bb75f0d0df2ec98c695f766ced8b79eacbf |
| waiNSFWIllustrious_v150.safetensors.seg15 | 268435456 | 229f274b897ed2035f28c841b31913ef905637b50f5023ab53ac0cdad40ea6fd |
| waiNSFWIllustrious_v150.safetensors.seg16 | 268435456 | c51956caa910163bc1a99ca87ede1f28a67399ef3957ed94dd724c78dfa3ed66 |
| waiNSFWIllustrious_v150.safetensors.seg17 | 268435456 | 5ea436c39c9b3b9537486b8f2729659baf9f482ce05994906eefb1997e8ebe99 |
| waiNSFWIllustrious_v150.safetensors.seg18 | 268435456 | a9090ab0deba7f4d00e575b776f856bf62a688e86331fe90ec5eaf044c5afd9c |
| waiNSFWIllustrious_v150.safetensors.seg19 | 268435456 | 165b016d68be660ec233827e0e7c70b43ccd04cb910dbf1cb3d0eea030f37942 |
| waiNSFWIllustrious_v150.safetensors.seg20 | 268435456 | 3039be3097b7acb95906afc4ee60283b4c3300e672d6db703febda00a56867f4 |
| waiNSFWIllustrious_v150.safetensors.seg21 | 268435456 | 042e373a50456e30d79b53d5b6a90090ed9a9a432c00a204b0374a31d3605159 |
| waiNSFWIllustrious_v150.safetensors.seg22 | 268435456 | 06e3e5f008e2805a510879b0e2f6f80a57b1f78fce3e61c7c1ca9f044ede630d |
| waiNSFWIllustrious_v150.safetensors.seg23 | 268435456 | de5d301234ca497348176826fb4c5ff6cc90f482d6d10b4f1417293503a067d7 |
| waiNSFWIllustrious_v150.safetensors.seg24 | 268435456 | 52a60a46ed83e44a7d8bd15f6cc579a7b3ec0e301ed889482610da9f1fec8150 |
| waiNSFWIllustrious_v150.safetensors.seg25 | 268435456 | 1d3998e2fba5c28a6d08a6e9afb5be9f3ba59c848aeba618b436f3567fb2cf09 |
| waiNSFWIllustrious_v150.safetensors.seg26 | 227154282 | 42cde62b4d3d8b4f6e02c303bc545a284f069666f7729016e919c747faa2b93f |
