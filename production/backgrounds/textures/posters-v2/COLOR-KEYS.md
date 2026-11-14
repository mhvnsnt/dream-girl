# Color-Key Library — AI Poster Pack V1 (V4 level)

The universe color language, measured from the finished posters. Every color
below was pulled from the actual PNGs — nothing guessed, nothing from memory.
If a background color needs to change, find its key here, name the new key,
and the swap happens on that key without touching the rest of the scene
(see §5 for the layer method and the proven swap).

## 0. The Sailor Moon pink — the key the owner asked for first

**SAILOR MOON PINK — `#FA00A7` — RGB 250, 0, 167 — HSV 317°, 100%, 98%**
(closest common name: deep pink). This is the hot pink background of
`v2_sailor-moon.png`, the full-bleed sky behind Sailor Moon, upper two-thirds
and all four corners of the poster.

How it was measured — two independent methods agree within 2 RGB units:
- **Direct sampling** (own-eyes patch picks, 6 pure-background patches — four
  corners + left/right mid-edges): combined median **#FA00A7**
  RGB [250, 0, 167]. Per-patch medians: #FA01A8, #F900A7, #FB00A9,
  #F900A7, #F701A5, #F9077C (the right mid-edge reads slightly deeper — a
  sparkle edge — the other five agree within 3 units).
- **KMeans cluster center**: **#F902A8** RGB [249, 2, 168], 38.08% of the poster, border_share 0.752 (75% of the image border is this color) — role: background — dominant.
- Working range for the pink as it actually renders across the poster:
  **#F900A7 – #FB00A9** (the AI gradient shifts a few units corner to corner).
  Use **#FA00A7** as the canonical key.

Related pinks in the same poster (do not confuse with the background key):
- `#A60D6A` RGB [166, 13, 106] — 2.23% — accent / effects, middle-center — the deeper shaded pink (hair shadow / bow shade).

## 1. Method — what tool, what counting rule

**Tool survey (researched 2026-11-14):** Adobe Color (harmony-aware extraction,
proprietary, web-only — no local batch); ColorThief v2.6.0 (MMCQ median-cut, the
JS gold standard — browser/Node, not a Python batch tool); Vibrant.js /
node-vibrant v4.0.2 (semantic swatches — Vibrant/Muted/Dark — for UI theming);
scikit-learn KMeans + Pillow (the standard Python batch workflow); ImageMagick
`-colors` (median-cut CLI); extcolors (Python color counting).

**Wired in here (all free, local, deterministic):** our own numpy KMeans
(Lloyd's algorithm, k-means++ init, fixed seed 42) — the same algorithm as the
scikit-learn workflow, written as original code so there is no install risk on
this VM — plus Pillow MEDIANCUT quantize as the cross-check for distinct-color
counts. No purchase, no account, no upload anywhere.

- Working palette per poster: **K=12 clusters**, fit on a 150×213 LANCZOS
  downsample. Spatial stats (centroid, bounding box, border share) on that grid.
- **Distinct colors** per poster: Pillow quantize to 256 colors (MEDIANCUT) on the
  full 600×850 image; count colors covering ≥ 0.1% of pixels. The raw unique
  count is also recorded — AI gradients and grain inflate it (16k–221k per
  poster), so the ≥0.1% count is the honest working number.
- **Roles** are heuristic labels from coverage + border share + saturation/value +
  centroid — a working label, not a claim about the artist's intent. Rules:
  background — dominant (≥8% coverage and ≥50% of the image border is that
  color); background (≥30% of the border); background — field (big flat backdrop
  inside a frame, hello-kitty only, own-eyes override); background — scene (busy)
  (no single color owns the border — the most border-touching cluster);
  character — main (≥3%, central); accent / effects (saturated, <8%);
  shading — dark (value <28%); highlight — light; character — detail / shading.
- **Universe palette**: weighted KMeans, K=24, over all 408 poster palette
  colors, weighted by coverage. Coverage total = sum of % coverage across the
  34 posters (max 3400).

**Totals:** 34 posters. Distinct colors (≥0.1%) summed across
posters: **7838** (mean 230 per poster). That sum counts repeats — the same pink in two posters counts twice. The
universe palette (§2) is the de-duplicated view: 24 recurring colors.

## 2. Universe master palette — ranked by total coverage

| # | Key | RGB | Name | Total coverage | In how many posters |
|---|---|-----|------|----------------|---------------------|
| 1 | `#F4EAEC` | 244, 234, 236 | beige | 638.83% | 32 / 34 |
| 2 | `#060507` | 6, 5, 7 | black | 527.94% | 27 / 34 |
| 3 | `#191C24` | 25, 28, 36 | black | 255.14% | 23 / 34 |
| 4 | `#243549` | 36, 53, 73 | midnight blue | 183.44% | 20 / 34 |
| 5 | `#6B5557` | 107, 85, 87 | gray | 160.28% | 26 / 34 |
| 6 | `#1F73A9` | 31, 115, 169 | teal | 140.98% | 15 / 34 |
| 7 | `#75B6DE` | 117, 182, 222 | sky blue | 132.79% | 15 / 34 |
| 8 | `#A28C6D` | 162, 140, 109 | gray | 128.16% | 19 / 34 |
| 9 | `#B6AFAD` | 182, 175, 173 | silver | 119.33% | 25 / 34 |
| 10 | `#172F7C` | 23, 47, 124 | midnight blue | 115.0% | 10 / 34 |
| 11 | `#F2DD9E` | 242, 221, 158 | khaki | 113.88% | 15 / 34 |
| 12 | `#F795BD` | 247, 149, 189 | light pink | 108.6% | 8 / 34 |
| 13 | `#632421` | 99, 36, 33 | maroon | 104.7% | 17 / 34 |
| 14 | `#F8C648` | 248, 198, 72 | coral | 103.56% | 11 / 34 |
| 15 | `#D1262A` | 209, 38, 42 | crimson | 96.87% | 11 / 34 |
| 16 | `#DE6F40` | 222, 111, 64 | coral | 88.55% | 11 / 34 |
| 17 | `#E45A90` | 228, 90, 144 | hot pink | 88.17% | 9 / 34 |
| 18 | `#63269A` | 99, 38, 154 | indigo | 61.5% | 6 / 34 |
| 19 | `#F80399` | 248, 3, 153 | deep pink | 53.66% | 2 / 34 |
| 20 | `#E83BD1` | 232, 59, 209 | hot pink | 43.49% | 3 / 34 |
| 21 | `#8F57AC` | 143, 87, 172 | gray | 41.51% | 8 / 34 |
| 22 | `#1BCDE1` | 27, 205, 225 | turquoise | 36.19% | 6 / 34 |
| 23 | `#CD90F0` | 205, 144, 240 | violet | 31.55% | 4 / 34 |
| 24 | `#7804E2` | 120, 4, 226 | purple | 25.87% | 2 / 34 |

Reading it: **#F4EAEC** (pale paper pink-white) is the most-used color in the
universe — paper, skin highlights, white clothing. **#060507** (near-black) is
second — outlines, hair, dark backgrounds. The pinks cluster hard: the diary-pink
family (#F4EAEC, #FD62A3-class pinks, #FA00A7 Sailor Moon pink) is the universe's
light; the dark pole is near-black + dark slate (#191C24, #243549). That light/dark
split IS the color language: pastel pink against near-black, with saturated
character colors (red bow, blue skirt, gold hair) doing the focal work.

## 3. Per-poster color keys

One table per poster. Region is a 3×3 grid (top/middle/bottom × left/center/right)
from the color's centroid; bbox is the color's full extent in % of the image.
Swatch sheet per poster: `swatches/<file>-swatches.jpg`.

### v2_akane.png — Psycho-Pass / Akane Tsunemori

Distinct colors (≥0.1%): **228** · raw unique: 192,763

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#24242B` | 36, 36, 43 | 238.3° 15.8% 16.7% | black | 27.62% | character — main | middle-center | 51.1%, 58.9% | x 0.0–100.0% y 0.0–100.0% |
| `#050506` | 5, 5, 6 | 245.8° 17.5% 2.4% | black | 14.4% | character — main | bottom-center | 49.7%, 69.9% | x 0.0–100.0% y 0.0–100.0% |
| `#F3F0FB` | 243, 240, 251 | 259.6° 4.2% 98.2% | lavender | 8.94% | background — scene (busy) | middle-center | 51.7%, 45.5% | x 0.0–100.0% y 0.0–100.0% |
| `#BC9AA6` | 188, 154, 166 | 339.1° 18.5% 73.9% | tan | 8.37% | character — main | middle-center | 49.1%, 36.7% | x 0.0–100.0% y 0.0–100.0% |
| `#7A6678` | 122, 102, 120 | 307.7° 17.1% 48.0% | gray | 7.56% | character — main | middle-center | 50.5%, 51.2% | x 0.0–100.0% y 0.5–100.0% |
| `#0E2E63` | 14, 46, 99 | 217.6° 86.2% 38.9% | midnight blue | 7.07% | character — main | top-center | 45.7%, 24.7% | x 0.0–100.0% y 0.0–90.6% |
| `#E9B2F4` | 233, 178, 244 | 290.4° 27.0% 95.5% | pink | 6.66% | character — main | middle-center | 54.7%, 54.2% | x 0.0–100.0% y 0.0–100.0% |
| `#2947B9` | 41, 71, 185 | 227.5° 77.8% 72.7% | royal blue | 6.04% | character — main | top-center | 48.4%, 32.1% | x 0.0–100.0% y 0.0–84.4% |
| `#B879EA` | 184, 121, 234 | 273.3° 48.4% 91.8% | violet | 3.69% | character — main | middle-center | 41.9%, 47.3% | x 0.0–100.0% y 0.0–100.0% |
| `#6761E1` | 103, 97, 225 | 242.6° 56.8% 88.2% | royal blue | 3.65% | character — main | top-center | 44.5%, 32.1% | x 0.0–100.0% y 0.0–89.2% |
| `#97DCF1` | 151, 220, 241 | 193.5° 37.4% 94.4% | sky blue | 3.12% | character — main | middle-center | 49.7%, 48.3% | x 0.0–100.0% y 0.0–94.3% |
| `#4DA5DD` | 77, 165, 221 | 203.3° 65.0% 86.7% | royal blue | 2.88% | accent / effects | top-center | 57.5%, 32.6% | x 0.0–100.0% y 0.0–85.4% |

Background key(s): `#F3F0FB` (8.94%, background — scene (busy))

### v2_asta.png — Black Clover / Asta

Distinct colors (≥0.1%): **240** · raw unique: 174,851

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#030706` | 3, 7, 6 | 163.3° 62.3% 2.7% | black | 23.13% | background — scene (busy) | top-center | 51.6%, 29.0% | x 0.0–100.0% y 0.0–99.5% |
| `#F6FDFB` | 246, 253, 251 | 162.7° 2.8% 99.2% | white | 13.34% | character — main | middle-center | 41.1%, 62.4% | x 0.0–100.0% y 0.5–100.0% |
| `#102C26` | 16, 44, 38 | 165.5° 64.4% 17.4% | black | 11.88% | character — main | middle-center | 58.5%, 44.0% | x 0.0–100.0% y 0.5–100.0% |
| `#E8DFC2` | 232, 223, 194 | 46.7° 16.0% 90.8% | peach | 8.38% | character — main | middle-center | 51.8%, 40.6% | x 0.0–95.3% y 0.0–100.0% |
| `#175343` | 23, 83, 67 | 164.2° 72.3% 32.7% | dark green | 7.57% | character — main | middle-center | 56.2%, 60.9% | x 0.0–100.0% y 0.0–100.0% |
| `#887F6A` | 136, 127, 106 | 42.4° 22.2% 53.5% | gray | 6.8% | character — main | middle-center | 53.0%, 40.4% | x 0.0–100.0% y 0.0–100.0% |
| `#5FE7A2` | 95, 231, 162 | 149.4° 59.0% 90.7% | turquoise | 5.87% | character — main | bottom-center | 38.1%, 71.5% | x 0.0–100.0% y 0.0–100.0% |
| `#29D895` | 41, 216, 149 | 157.0° 80.9% 84.8% | turquoise | 5.56% | character — main | bottom-center | 41.4%, 75.8% | x 0.0–100.0% y 0.0–100.0% |
| `#5F4C36` | 95, 76, 54 | 32.1° 43.5% 37.2% | brown | 4.74% | character — main | middle-center | 63.7%, 60.3% | x 0.0–100.0% y 0.0–100.0% |
| `#A6EFC7` | 166, 239, 199 | 147.6° 30.6% 93.7% | silver | 4.51% | character — main | middle-center | 38.0%, 60.9% | x 0.0–100.0% y 0.0–100.0% |
| `#C4B086` | 196, 176, 134 | 41.0° 31.4% 76.7% | tan | 4.14% | character — main | middle-center | 55.5%, 51.0% | x 0.0–96.6% y 0.0–100.0% |
| `#1B9571` | 27, 149, 113 | 162.3° 81.9% 58.4% | teal | 4.08% | character — main | bottom-center | 45.4%, 69.9% | x 0.0–100.0% y 0.0–100.0% |

Background key(s): `#030706` (23.13%, background — scene (busy))

### v2_bakugo.png — My Hero Academia / Bakugo

Distinct colors (≥0.1%): **245** · raw unique: 185,629

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#FBF7AF` | 251, 247, 175 | 57.0° 30.2% 98.3% | peach | 17.97% | character — main | middle-center | 38.8%, 66.3% | x 0.0–94.0% y 6.6–98.6% |
| `#070404` | 7, 4, 4 | 357.4° 43.3% 2.7% | black | 15.86% | character — main | middle-center | 44.0%, 51.2% | x 0.0–100.0% y 0.0–100.0% |
| `#E87C4B` | 232, 124, 75 | 18.9° 67.7% 90.9% | coral | 9.46% | background — scene (busy) | middle-center | 51.8%, 62.2% | x 0.0–100.0% y 0.0–100.0% |
| `#FBE135` | 251, 225, 53 | 52.1° 79.1% 98.5% | gold | 8.97% | character — main | middle-center | 53.2%, 54.5% | x 0.0–100.0% y 0.0–100.0% |
| `#52181E` | 82, 24, 30 | 354.1° 70.1% 32.1% | maroon | 8.67% | character — main | middle-center | 50.5%, 47.4% | x 0.0–100.0% y 0.0–100.0% |
| `#DD3412` | 221, 52, 18 | 10.2° 91.9% 86.6% | crimson | 7.92% | character — main | middle-center | 53.3%, 62.0% | x 0.0–100.0% y 4.2–100.0% |
| `#924857` | 146, 72, 87 | 348.2° 50.3% 57.1% | brown | 7.53% | character — main | middle-center | 51.5%, 40.8% | x 0.0–100.0% y 0.0–100.0% |
| `#F5F4EF` | 245, 244, 239 | 47.8° 2.4% 96.0% | beige | 7.41% | character — main | middle-center | 43.2%, 51.1% | x 0.0–100.0% y 0.0–95.3% |
| `#AAA9D1` | 170, 169, 209 | 241.2° 19.1% 82.1% | silver | 4.8% | character — main | middle-center | 51.3%, 37.6% | x 2.0–100.0% y 0.0–95.3% |
| `#193EA0` | 25, 62, 160 | 223.3° 84.5% 62.7% | midnight blue | 4.32% | accent / effects | top-right | 84.2%, 7.3% | x 20.8–100.0% y 0.0–43.9% |
| `#4C82F2` | 76, 130, 242 | 220.6° 68.6% 94.9% | royal blue | 3.86% | character — main | top-center | 60.0%, 19.5% | x 21.5–100.0% y 0.0–40.1% |
| `#2E60CF` | 46, 96, 207 | 221.5° 77.6% 81.2% | royal blue | 3.25% | accent / effects | top-right | 70.7%, 13.7% | x 20.8–100.0% y 0.0–41.0% |

Background key(s): `#E87C4B` (9.46%, background — scene (busy))

### v2_deku.png — My Hero Academia / Deku

Distinct colors (≥0.1%): **233** · raw unique: 202,976

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#020303` | 2, 3, 3 | 204.3° 41.2% 1.2% | black | 18.11% | character — main | middle-center | 49.7%, 50.1% | x 0.0–100.0% y 0.0–100.0% |
| `#EAF5F2` | 234, 245, 242 | 162.7° 4.6% 96.1% | lavender | 14.72% | character — main | middle-center | 47.8%, 63.6% | x 0.0–100.0% y 0.0–100.0% |
| `#10786A` | 16, 120, 106 | 171.8° 86.5% 47.1% | teal | 14.0% | character — main | middle-center | 55.3%, 36.7% | x 0.0–100.0% y 0.0–100.0% |
| `#0E2326` | 14, 35, 38 | 187.0° 62.2% 14.9% | black | 11.0% | background — scene (busy) | middle-center | 55.7%, 33.3% | x 0.0–100.0% y 0.0–100.0% |
| `#204452` | 32, 68, 82 | 196.2° 61.1% 32.0% | midnight blue | 8.74% | character — main | middle-center | 42.8%, 43.7% | x 0.0–100.0% y 0.0–100.0% |
| `#A2E4E9` | 162, 228, 233 | 183.5° 30.3% 91.2% | sky blue | 7.77% | character — main | middle-center | 45.2%, 56.2% | x 0.0–100.0% y 0.0–100.0% |
| `#5BB3D2` | 91, 179, 210 | 195.5° 56.8% 82.2% | turquoise | 6.11% | character — main | middle-center | 44.1%, 59.8% | x 0.0–100.0% y 1.9–100.0% |
| `#F4F041` | 244, 240, 65 | 58.6° 73.3% 95.8% | yellow | 5.47% | character — main | middle-right | 76.6%, 60.0% | x 12.8–100.0% y 27.4–80.7% |
| `#3B7C9C` | 59, 124, 156 | 199.8° 61.8% 61.0% | teal | 5.21% | character — main | middle-left | 31.3%, 53.2% | x 0.0–100.0% y 0.0–100.0% |
| `#8AD596` | 138, 213, 150 | 129.4° 35.2% 83.7% | silver | 4.51% | character — main | middle-center | 46.4%, 53.7% | x 0.0–100.0% y 0.0–100.0% |
| `#6B6F5B` | 107, 111, 91 | 72.0° 17.6% 43.5% | gray | 3.43% | character — main | middle-center | 49.9%, 54.5% | x 0.7–100.0% y 0.0–100.0% |
| `#991D22` | 153, 29, 34 | 357.4° 81.3% 59.9% | brown | 0.93% | accent / effects | middle-center | 56.5%, 62.6% | x 32.2–77.2% y 50.9–100.0% |

Background key(s): `#0E2326` (11.0%, background — scene (busy))

### v2_ghoul-mask.png — Tokyo Ghoul / Ghoul mask silhouette

Distinct colors (≥0.1%): **246** · raw unique: 98,864

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#030202` | 3, 2, 2 | 15.5° 16.4% 1.0% | black | 33.44% | background — dominant | middle-center | 51.8%, 52.7% | x 0.0–100.0% y 0.0–100.0% |
| `#F81C25` | 248, 28, 37 | 357.5° 88.8% 97.1% | crimson | 14.97% | character — main | middle-center | 50.4%, 41.5% | x 0.0–100.0% y 1.4–93.4% |
| `#0F090A` | 15, 9, 10 | 349.0° 41.6% 5.8% | black | 11.79% | character — main | middle-center | 49.2%, 37.5% | x 0.0–100.0% y 0.0–100.0% |
| `#191A20` | 25, 26, 32 | 232.9° 19.4% 12.4% | black | 9.69% | character — main | middle-center | 44.3%, 52.1% | x 0.0–100.0% y 0.0–76.9% |
| `#501319` | 80, 19, 25 | 354.6° 76.2% 31.3% | maroon | 6.13% | character — main | middle-center | 47.8%, 59.5% | x 0.0–100.0% y 0.0–100.0% |
| `#9C1821` | 156, 24, 33 | 356.0° 84.8% 61.3% | brown | 5.41% | character — main | middle-center | 51.0%, 57.7% | x 0.0–100.0% y 0.0–96.7% |
| `#2F090B` | 47, 9, 11 | 357.1° 80.0% 18.3% | black | 5.41% | character — main | middle-center | 50.2%, 52.6% | x 0.0–100.0% y 0.0–100.0% |
| `#74141B` | 116, 20, 27 | 356.1° 82.4% 45.5% | maroon | 4.97% | character — main | middle-center | 52.7%, 55.2% | x 0.0–100.0% y 0.0–100.0% |
| `#C51B25` | 197, 27, 37 | 356.5° 86.5% 77.4% | crimson | 4.58% | character — main | middle-center | 51.7%, 56.7% | x 0.0–100.0% y 0.0–92.5% |
| `#2D292D` | 45, 41, 45 | 302.6° 10.5% 17.8% | midnight blue | 2.87% | shading — dark | middle-center | 45.3%, 47.9% | x 0.0–100.0% y 0.0–79.2% |
| `#5F4F53` | 95, 79, 83 | 346.0° 16.6% 37.1% | gray | 0.58% | character — detail / shading | middle-center | 44.7%, 55.5% | x 0.0–100.0% y 10.8–85.8% |
| `#B3B1AF` | 179, 177, 175 | 33.4° 2.0% 70.0% | silver | 0.16% | character — detail / shading | top-center | 50.6%, 31.9% | x 29.5–67.1% y 21.7–68.9% |

Background key(s): `#030202` (33.44%, background — dominant)

### v2_goku.png — Dragon Ball Z / Goku

Distinct colors (≥0.1%): **236** · raw unique: 169,497

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#12267E` | 18, 38, 126 | 228.9° 85.8% 49.4% | midnight blue | 16.66% | character — main | top-center | 50.8%, 20.2% | x 0.0–100.0% y 0.0–99.5% |
| `#F1B0A9` | 241, 176, 169 | 6.4° 30.0% 94.5% | light pink | 12.6% | character — main | middle-center | 43.5%, 49.7% | x 0.0–100.0% y 0.0–98.6% |
| `#CA5C97` | 202, 92, 151 | 327.9° 54.3% 79.2% | hot pink | 11.45% | character — main | middle-center | 49.6%, 47.3% | x 0.0–100.0% y 0.0–98.6% |
| `#FBF8E2` | 251, 248, 226 | 53.7° 9.8% 98.4% | beige | 10.61% | character — main | middle-center | 51.2%, 63.6% | x 0.0–100.0% y 5.2–98.6% |
| `#C94A19` | 201, 74, 25 | 16.7° 87.5% 78.7% | brown | 10.55% | character — main | bottom-center | 53.5%, 67.5% | x 3.4–92.6% y 16.0–97.2% |
| `#894AA8` | 137, 74, 168 | 280.0° 56.3% 66.0% | gray | 9.08% | character — main | middle-center | 54.1%, 45.1% | x 0.0–100.0% y 0.0–98.6% |
| `#4E40A4` | 78, 64, 164 | 248.3° 61.3% 64.4% | indigo | 8.68% | character — main | top-center | 50.4%, 30.2% | x 0.0–100.0% y 0.0–98.6% |
| `#FBF793` | 251, 247, 147 | 57.8° 41.5% 98.3% | khaki | 6.61% | character — main | middle-center | 52.5%, 57.9% | x 2.0–96.6% y 0.0–98.1% |
| `#261110` | 38, 17, 16 | 1.0° 57.5% 15.0% | black | 5.93% | background — scene (busy) | bottom-center | 47.1%, 74.9% | x 0.0–100.0% y 18.9–100.0% |
| `#092034` | 9, 32, 52 | 208.5° 82.2% 20.3% | black | 3.72% | character — main | middle-center | 48.5%, 64.8% | x 0.0–98.7% y 0.0–99.5% |
| `#1775A4` | 23, 117, 164 | 199.9° 86.1% 64.2% | teal | 2.28% | accent / effects | bottom-center | 48.2%, 88.7% | x 0.0–100.0% y 27.4–99.1% |
| `#77D1DA` | 119, 209, 218 | 185.3° 45.3% 85.5% | sky blue | 1.84% | character — detail / shading | bottom-center | 46.2%, 89.9% | x 4.7–100.0% y 19.8–99.1% |

Background key(s): `#261110` (5.93%, background — scene (busy))

### v2_hello-kitty.png — Sanrio / Hello Kitty

Distinct colors (≥0.1%): **203** · raw unique: 46,248

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#FDD4E4` | 253, 212, 228 | 337.1° 16.3% 99.4% | pink | 41.26% | background — field (pastel pink backdrop) | middle-center | 48.7%, 44.0% | x 2.7–97.3% y 2.4–98.1% |
| `#FEFDFE` | 254, 253, 254 | 318.1° 0.4% 99.6% | white | 19.61% | character — main | middle-center | 51.7%, 52.4% | x 2.7–97.3% y 2.8–98.1% |
| `#F60573` | 246, 5, 115 | 332.6° 98.1% 96.4% | deep pink | 15.58% | character — main | middle-center | 46.8%, 59.1% | x 8.1–93.3% y 9.0–93.4% |
| `#FB93BC` | 251, 147, 188 | 336.0° 41.5% 98.3% | light pink | 11.36% | background — dominant | middle-center | 47.5%, 47.4% | x 0.0–100.0% y 0.0–100.0% |
| `#EDBCD1` | 237, 188, 209 | 333.9° 20.4% 92.8% | pink | 3.28% | character — main | middle-center | 59.9%, 47.8% | x 2.7–98.0% y 2.4–98.1% |
| `#090505` | 9, 5, 5 | 353.3° 46.4% 3.7% | black | 2.49% | shading — dark | middle-center | 56.3%, 62.7% | x 24.8–89.3% y 39.6–84.0% |
| `#C4150A` | 196, 21, 10 | 3.5° 94.9% 76.7% | brown | 1.44% | accent / effects | middle-right | 67.0%, 52.1% | x 36.2–85.2% y 40.6–84.4% |
| `#E74B95` | 231, 75, 149 | 331.4° 67.8% 90.7% | hot pink | 1.37% | accent / effects | middle-center | 48.8%, 52.9% | x 7.4–92.6% y 9.0–93.4% |
| `#3A3334` | 58, 51, 52 | 348.2° 12.0% 22.6% | midnight blue | 1.01% | shading — dark | middle-center | 56.7%, 66.6% | x 24.8–89.3% y 39.6–83.5% |
| `#6F6366` | 111, 99, 102 | 344.4° 10.6% 43.3% | gray | 0.96% | character — detail / shading | middle-center | 56.1%, 65.9% | x 26.2–89.3% y 39.6–83.5% |
| `#A79D9B` | 167, 157, 155 | 10.6° 7.5% 65.5% | tan | 0.87% | character — detail / shading | middle-center | 56.0%, 63.5% | x 24.2–89.9% y 39.6–83.0% |
| `#5D0C16` | 93, 12, 22 | 352.3° 87.3% 36.4% | maroon | 0.76% | accent / effects | middle-center | 62.4%, 65.3% | x 34.2–85.9% y 40.1–84.0% |

Background key(s): `#FDD4E4` (41.26%, background — field (pastel pink backdrop)); `#FB93BC` (11.36%, background — dominant)

### v2_hiei.png — Yu Yu Hakusho / Hiei

Distinct colors (≥0.1%): **231** · raw unique: 121,331

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#020202` | 2, 2, 2 | 233.6° 22.4% 0.9% | black | 47.55% | background — dominant | middle-center | 47.9%, 60.2% | x 0.0–100.0% y 0.0–100.0% |
| `#35344F` | 53, 52, 79 | 243.3° 34.0% 30.8% | midnight blue | 14.12% | character — main | middle-center | 53.6%, 47.1% | x 0.0–100.0% y 0.0–81.1% |
| `#1A1726` | 26, 23, 38 | 253.0° 41.0% 15.0% | black | 8.15% | character — main | middle-center | 50.0%, 38.5% | x 0.0–100.0% y 0.0–81.1% |
| `#E3BDF6` | 227, 189, 246 | 280.5° 23.2% 96.4% | lavender | 5.79% | character — main | middle-center | 53.4%, 45.2% | x 0.0–100.0% y 0.0–80.7% |
| `#524E7C` | 82, 78, 124 | 245.5° 37.3% 48.6% | gray | 5.11% | character — main | middle-center | 53.5%, 33.5% | x 0.0–100.0% y 0.0–81.1% |
| `#7E67B1` | 126, 103, 177 | 258.7° 41.6% 69.3% | gray | 3.74% | character — main | top-center | 44.9%, 30.4% | x 0.0–100.0% y 0.0–80.7% |
| `#BAB3EA` | 186, 179, 234 | 247.4° 23.4% 91.9% | silver | 3.39% | character — main | top-center | 53.4%, 23.2% | x 0.0–100.0% y 0.0–80.7% |
| `#F8DED7` | 248, 222, 215 | 12.6° 13.4% 97.4% | beige | 3.22% | character — main | middle-center | 54.9%, 50.9% | x 0.0–100.0% y 0.0–80.7% |
| `#F29D73` | 242, 157, 115 | 19.8° 52.4% 95.0% | salmon | 2.85% | character — detail / shading | middle-center | 46.8%, 47.6% | x 26.8–75.8% y 31.1–80.7% |
| `#9F96C3` | 159, 150, 195 | 252.0° 23.1% 76.6% | silver | 2.3% | character — detail / shading | top-center | 55.9%, 26.0% | x 0.0–100.0% y 0.0–80.2% |
| `#B16FE9` | 177, 111, 233 | 272.5° 52.6% 91.4% | violet | 2.18% | character — detail / shading | middle-center | 51.3%, 46.0% | x 0.0–100.0% y 0.0–80.7% |
| `#A25645` | 162, 86, 69 | 10.8° 57.3% 63.5% | brown | 1.58% | accent / effects | middle-center | 46.9%, 47.4% | x 15.4–76.5% y 30.2–80.7% |

Background key(s): `#020202` (47.55%, background — dominant)

### v2_ichigo.png — Bleach / Ichigo Kurosaki

Distinct colors (≥0.1%): **237** · raw unique: 154,081

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#020202` | 2, 2, 2 | 171.2° 20.2% 1.0% | black | 13.18% | character — main | bottom-center | 52.2%, 78.9% | x 0.0–100.0% y 5.7–100.0% |
| `#221931` | 34, 25, 49 | 262.0° 49.5% 19.4% | midnight blue | 11.91% | background — scene (busy) | middle-center | 49.3%, 36.1% | x 0.0–100.0% y 0.0–100.0% |
| `#C75252` | 199, 82, 82 | 360.0° 58.9% 78.1% | brown | 11.8% | character — main | middle-center | 48.2%, 50.4% | x 0.0–100.0% y 0.5–100.0% |
| `#F58C35` | 245, 140, 53 | 27.2° 78.3% 95.9% | coral | 10.88% | character — main | middle-center | 47.7%, 41.0% | x 0.0–100.0% y 0.0–100.0% |
| `#5A3666` | 90, 54, 102 | 285.0° 46.8% 40.1% | indigo | 10.82% | character — main | top-center | 48.6%, 24.9% | x 0.0–100.0% y 2.8–100.0% |
| `#FCCD3D` | 252, 205, 61 | 45.4° 75.9% 98.7% | gold | 8.06% | character — main | middle-center | 52.6%, 57.4% | x 0.0–100.0% y 0.9–93.9% |
| `#8C4260` | 140, 66, 96 | 335.6° 53.1% 54.9% | brown | 7.56% | character — main | middle-center | 49.3%, 34.0% | x 0.0–100.0% y 2.4–100.0% |
| `#FADA79` | 250, 218, 121 | 44.9° 51.7% 98.2% | khaki | 7.32% | character — main | bottom-center | 51.5%, 76.9% | x 0.0–100.0% y 0.0–100.0% |
| `#FBF9D6` | 251, 249, 214 | 56.6° 14.6% 98.4% | cream | 7.14% | character — main | middle-center | 51.8%, 64.3% | x 2.0–98.7% y 0.0–100.0% |
| `#2A225B` | 42, 34, 91 | 248.4° 62.1% 35.7% | midnight blue | 4.96% | accent / effects | top-center | 48.7%, 11.2% | x 0.0–100.0% y 0.0–99.5% |
| `#893034` | 137, 48, 52 | 357.1° 65.0% 53.7% | brown | 4.46% | character — main | bottom-center | 50.5%, 67.7% | x 0.0–100.0% y 0.0–100.0% |
| `#A6A29A` | 166, 162, 154 | 41.8° 7.6% 65.2% | tan | 1.91% | character — detail / shading | middle-center | 52.8%, 63.5% | x 5.4–98.0% y 4.7–99.5% |

Background key(s): `#221931` (11.91%, background — scene (busy))

### v2_joseph.png — JoJo's Bizarre Adventure / Joseph Joestar

Distinct colors (≥0.1%): **222** · raw unique: 137,713

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#FACA62` | 250, 202, 98 | 41.2° 60.8% 98.0% | khaki | 16.49% | character — main | middle-center | 51.8%, 62.8% | x 0.0–100.0% y 20.3–98.1% |
| `#0E131C` | 14, 19, 28 | 216.9° 51.3% 11.0% | black | 13.67% | character — main | middle-center | 44.2%, 61.0% | x 8.1–91.3% y 2.4–100.0% |
| `#F6A63A` | 246, 166, 58 | 34.3° 76.3% 96.6% | coral | 13.37% | character — main | middle-center | 52.2%, 66.4% | x 0.0–100.0% y 20.8–98.1% |
| `#E55C27` | 229, 92, 39 | 16.8° 82.9% 89.7% | coral | 10.89% | character — main | bottom-center | 45.9%, 75.9% | x 0.0–100.0% y 6.1–100.0% |
| `#56259B` | 86, 37, 155 | 265.0° 76.2% 61.0% | indigo | 10.03% | background — scene (busy) | top-center | 50.9%, 5.1% | x 0.0–100.0% y 0.0–28.3% |
| `#AD42BA` | 173, 66, 186 | 293.5° 64.4% 72.9% | hot pink | 9.1% | character — main | top-center | 52.1%, 19.0% | x 0.0–100.0% y 9.0–38.7% |
| `#92DE4B` | 146, 222, 75 | 91.0° 66.4% 86.9% | tan | 7.63% | character — main | middle-center | 55.6%, 56.8% | x 18.1–90.6% y 25.5–99.5% |
| `#E75572` | 231, 85, 114 | 348.0° 63.2% 90.4% | salmon | 5.79% | character — main | top-center | 50.8%, 31.6% | x 0.0–100.0% y 25.9–42.5% |
| `#8F4214` | 143, 66, 20 | 22.5° 86.1% 56.1% | brown | 5.28% | character — main | top-center | 45.9%, 33.2% | x 8.1–91.9% y 4.7–100.0% |
| `#F9F2C9` | 249, 242, 201 | 52.3° 19.2% 97.5% | cream | 3.2% | character — main | middle-center | 50.9%, 54.1% | x 0.0–100.0% y 27.8–87.7% |
| `#637D35` | 99, 125, 53 | 81.3° 57.9% 49.1% | olive | 3.01% | character — main | middle-center | 54.3%, 59.2% | x 8.7–91.3% y 23.6–100.0% |
| `#931E44` | 147, 30, 68 | 340.2° 79.9% 57.6% | brown | 1.54% | accent / effects | top-center | 46.4%, 32.5% | x 0.0–100.0% y 4.2–42.5% |

Background key(s): `#56259B` (10.03%, background — scene (busy))

### v2_jotaro.png — JoJo's Bizarre Adventure / Jotaro Kujo

Distinct colors (≥0.1%): **226** · raw unique: 125,587

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#030304` | 3, 3, 4 | 239.4° 31.7% 1.5% | black | 35.81% | character — main | middle-center | 53.5%, 64.5% | x 0.0–100.0% y 0.9–100.0% |
| `#5302E7` | 83, 2, 231 | 261.2° 99.3% 90.7% | blue | 12.02% | character — main | middle-center | 41.7%, 50.1% | x 0.0–100.0% y 0.0–100.0% |
| `#E86EF4` | 232, 110, 244 | 294.9° 54.8% 95.6% | violet | 9.47% | character — main | top-center | 63.1%, 26.3% | x 3.4–100.0% y 3.3–59.0% |
| `#9303EC` | 147, 3, 236 | 277.1° 98.5% 92.4% | purple | 9.03% | background | top-center | 34.4%, 17.3% | x 0.0–100.0% y 0.0–62.3% |
| `#F5EADC` | 245, 234, 220 | 34.3° 10.1% 95.9% | beige | 6.48% | character — main | middle-center | 54.0%, 39.9% | x 12.1–100.0% y 5.7–82.5% |
| `#282340` | 40, 35, 64 | 249.8° 45.7% 25.1% | midnight blue | 5.77% | character — main | middle-center | 50.4%, 53.6% | x 0.0–100.0% y 0.5–100.0% |
| `#9B99AA` | 155, 153, 170 | 248.5° 10.1% 66.7% | gray | 5.56% | character — main | middle-center | 38.7%, 61.5% | x 0.0–100.0% y 5.2–92.0% |
| `#6579E9` | 101, 121, 233 | 231.1° 56.5% 91.4% | royal blue | 5.0% | character — main | middle-center | 52.3%, 59.4% | x 0.0–100.0% y 1.4–100.0% |
| `#6D545D` | 109, 84, 93 | 337.8° 22.8% 42.8% | gray | 3.7% | character — main | middle-center | 49.1%, 44.1% | x 0.0–100.0% y 1.4–92.0% |
| `#424492` | 66, 68, 146 | 238.5° 55.0% 57.4% | midnight blue | 3.67% | character — main | middle-center | 52.8%, 51.9% | x 0.0–100.0% y 0.0–100.0% |
| `#C39C4E` | 195, 156, 78 | 40.0° 60.1% 76.5% | coral | 2.0% | accent / effects | middle-center | 46.8%, 35.2% | x 13.4–88.6% y 5.7–65.6% |
| `#A84ECC` | 168, 78, 204 | 282.8° 61.6% 79.9% | violet | 1.51% | accent / effects | middle-center | 58.5%, 34.3% | x 3.4–100.0% y 2.8–66.0% |

Background key(s): `#9303EC` (9.03%, background)

### v2_kakashi.png — Naruto / Kakashi Hatake

Distinct colors (≥0.1%): **246** · raw unique: 188,086

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#F8F6EC` | 248, 246, 236 | 46.6° 4.9% 97.4% | beige | 20.16% | character — main | middle-center | 64.9%, 49.9% | x 0.0–100.0% y 0.0–100.0% |
| `#0C0A12` | 12, 10, 18 | 251.8° 43.8% 7.1% | black | 12.29% | character — main | bottom-center | 38.0%, 75.2% | x 0.0–100.0% y 0.0–100.0% |
| `#392B24` | 57, 43, 36 | 18.7° 36.5% 22.4% | black | 11.13% | background — scene (busy) | middle-center | 34.6%, 56.1% | x 0.0–100.0% y 0.0–100.0% |
| `#B17F52` | 177, 127, 82 | 28.9° 53.9% 69.3% | gray | 8.97% | character — main | middle-center | 53.0%, 65.9% | x 0.0–100.0% y 4.7–100.0% |
| `#734E2E` | 115, 78, 46 | 28.6° 60.2% 44.9% | brown | 8.77% | character — main | middle-center | 38.6%, 45.7% | x 0.0–100.0% y 0.0–100.0% |
| `#415771` | 65, 87, 113 | 212.9° 42.2% 44.4% | midnight blue | 6.59% | character — main | bottom-center | 44.3%, 68.5% | x 2.0–98.0% y 4.7–100.0% |
| `#F7B727` | 247, 183, 39 | 41.6° 84.1% 96.7% | orange | 6.38% | character — main | top-center | 55.0%, 22.9% | x 0.0–100.0% y 0.0–58.0% |
| `#D0591F` | 208, 89, 31 | 19.4° 84.9% 81.7% | brown | 6.1% | accent / effects | top-center | 46.8%, 12.5% | x 0.0–100.0% y 0.0–53.8% |
| `#DDD2BA` | 221, 210, 186 | 41.3° 15.7% 86.6% | silver | 5.73% | character — main | middle-center | 61.2%, 50.2% | x 0.0–100.0% y 0.5–99.5% |
| `#97979A` | 151, 151, 154 | 233.4° 1.9% 60.3% | gray | 4.85% | character — main | middle-center | 52.9%, 39.3% | x 0.0–100.0% y 5.2–100.0% |
| `#FAE053` | 250, 224, 83 | 50.8° 67.0% 98.1% | khaki | 4.72% | character — main | top-center | 64.3%, 22.0% | x 0.0–100.0% y 0.0–58.0% |
| `#D4A972` | 212, 169, 114 | 33.5° 46.1% 83.2% | tan | 4.31% | character — main | middle-center | 43.1%, 45.9% | x 0.0–100.0% y 1.9–95.3% |

Background key(s): `#392B24` (11.13%, background — scene (busy))

### v2_kaneki.png — Tokyo Ghoul / Ken Kaneki

Distinct colors (≥0.1%): **254** · raw unique: 193,599

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#05080A` | 5, 8, 10 | 199.6° 53.5% 3.9% | black | 33.89% | background | middle-center | 50.5%, 49.7% | x 0.0–100.0% y 0.0–100.0% |
| `#152A33` | 21, 42, 51 | 198.3° 58.8% 19.8% | midnight blue | 18.08% | character — main | middle-center | 49.2%, 44.9% | x 0.0–100.0% y 10.4–100.0% |
| `#1F5462` | 31, 84, 98 | 192.7° 68.9% 38.6% | midnight blue | 13.12% | character — main | middle-center | 54.0%, 55.3% | x 0.0–100.0% y 10.4–100.0% |
| `#4E2B31` | 78, 43, 49 | 349.0° 44.4% 30.4% | maroon | 7.69% | character — main | middle-center | 41.5%, 56.1% | x 0.0–100.0% y 10.4–100.0% |
| `#884D49` | 136, 77, 73 | 4.0° 46.2% 53.4% | brown | 5.42% | character — main | middle-center | 41.6%, 52.3% | x 0.0–100.0% y 10.8–96.7% |
| `#1D8CA9` | 29, 140, 169 | 192.4° 82.6% 66.2% | teal | 3.6% | character — main | middle-center | 52.7%, 42.6% | x 16.1–92.6% y 11.8–95.3% |
| `#E9EEEC` | 233, 238, 236 | 160.0° 2.0% 93.2% | lavender | 3.53% | character — main | top-center | 55.4%, 31.8% | x 0.7–100.0% y 13.7–92.0% |
| `#CE7363` | 206, 115, 99 | 8.6° 51.8% 80.8% | salmon | 3.49% | character — main | middle-center | 50.8%, 55.7% | x 0.0–100.0% y 11.3–90.1% |
| `#9CC0CA` | 156, 192, 202 | 192.6° 22.7% 79.1% | silver | 3.47% | character — main | middle-center | 48.9%, 44.8% | x 8.1–100.0% y 13.7–93.4% |
| `#727E88` | 114, 126, 136 | 206.6° 16.1% 53.2% | gray | 3.27% | character — main | bottom-center | 48.7%, 67.2% | x 0.0–100.0% y 11.8–93.4% |
| `#EAAF91` | 234, 175, 145 | 20.2° 38.1% 91.7% | tan | 2.61% | character — detail / shading | middle-center | 62.7%, 53.4% | x 0.0–100.0% y 10.8–91.5% |
| `#D90E0F` | 217, 14, 15 | 359.6° 93.6% 85.3% | red | 1.82% | accent / effects | middle-center | 49.2%, 47.8% | x 16.8–84.6% y 27.8–100.0% |

Background key(s): `#05080A` (33.89%, background)

### v2_kurama.png — Yu Yu Hakusho / Kurama

Distinct colors (≥0.1%): **248** · raw unique: 208,408

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#EC2445` | 236, 36, 69 | 350.2° 84.6% 92.7% | crimson | 18.07% | character — main | middle-center | 45.4%, 49.1% | x 0.0–100.0% y 0.9–100.0% |
| `#0EA782` | 14, 167, 130 | 165.3° 91.8% 65.5% | teal | 12.42% | character — main | bottom-center | 58.8%, 70.6% | x 0.0–100.0% y 0.0–100.0% |
| `#5A0C14` | 90, 12, 20 | 353.3° 87.0% 35.2% | maroon | 12.14% | character — main | middle-center | 44.0%, 57.0% | x 0.0–100.0% y 0.5–100.0% |
| `#0F5145` | 15, 81, 69 | 169.1° 81.0% 31.7% | midnight blue | 10.03% | character — main | middle-center | 51.7%, 57.8% | x 0.0–100.0% y 0.0–100.0% |
| `#A51B30` | 165, 27, 48 | 350.8° 83.6% 64.6% | brown | 8.88% | character — main | middle-center | 47.3%, 47.3% | x 0.0–100.0% y 0.5–100.0% |
| `#F9DDD7` | 249, 221, 215 | 10.6° 13.8% 97.8% | beige | 8.5% | character — main | middle-center | 56.6%, 53.8% | x 18.1–96.6% y 14.2–100.0% |
| `#A6F2F4` | 166, 242, 244 | 182.0° 32.0% 95.7% | sky blue | 7.87% | character — main | top-center | 52.3%, 21.6% | x 5.4–97.3% y 0.5–63.7% |
| `#0A1A1D` | 10, 26, 29 | 190.9° 65.9% 11.5% | black | 7.34% | background | middle-center | 48.7%, 49.3% | x 0.0–100.0% y 0.0–100.0% |
| `#D5FBFA` | 213, 251, 250 | 177.4° 15.2% 98.5% | lavender | 4.59% | character — main | middle-center | 46.2%, 43.1% | x 5.4–96.6% y 5.7–67.9% |
| `#5E757C` | 94, 117, 124 | 194.4° 24.2% 48.6% | gray | 4.0% | character — main | top-center | 50.5%, 31.5% | x 2.0–98.0% y 0.5–99.5% |
| `#82B4BA` | 130, 180, 186 | 185.9° 30.2% 72.8% | sky blue | 3.52% | character — main | top-center | 51.1%, 27.6% | x 4.7–98.0% y 0.5–68.4% |
| `#D9908D` | 217, 144, 141 | 2.0° 35.0% 85.1% | tan | 2.63% | character — detail / shading | middle-center | 50.7%, 50.8% | x 0.0–97.3% y 10.8–100.0% |

Background key(s): `#0A1A1D` (7.34%, background)

### v2_logo-v2.png — Dream Girl / Logo — pink bunny mark

Distinct colors (≥0.1%): **180** · raw unique: 29,327

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#FD62A3` | 253, 98, 163 | 334.7° 61.4% 99.1% | hot pink | 41.66% | background — dominant | middle-center | 50.5%, 47.9% | x 0.0–100.0% y 0.0–100.0% |
| `#FEFEFE` | 254, 254, 254 | 315.2° 0.1% 99.7% | white | 26.66% | character — main | middle-center | 47.9%, 51.3% | x 6.0–97.3% y 3.8–100.0% |
| `#FA99BC` | 250, 153, 188 | 338.5° 38.7% 98.1% | light pink | 14.24% | character — main | middle-center | 52.8%, 53.0% | x 5.4–98.0% y 20.3–98.1% |
| `#030202` | 3, 2, 2 | 339.0° 26.7% 1.1% | black | 5.68% | character — main | middle-center | 49.3%, 49.7% | x 5.4–80.5% y 2.4–96.2% |
| `#F9D2E0` | 249, 210, 224 | 338.6° 15.4% 97.5% | pink | 4.55% | character — main | middle-center | 49.5%, 37.3% | x 5.4–97.3% y 3.8–99.1% |
| `#BE4878` | 190, 72, 120 | 335.3° 62.2% 74.5% | salmon | 1.44% | accent / effects | bottom-center | 48.9%, 79.8% | x 4.7–81.2% y 2.4–100.0% |
| `#2A1E22` | 42, 30, 34 | 338.5° 28.4% 16.4% | black | 1.3% | shading — dark | middle-center | 48.4%, 48.9% | x 5.4–80.5% y 2.4–96.2% |
| `#583C47` | 88, 60, 71 | 336.6° 32.6% 34.6% | midnight blue | 1.14% | character — detail / shading | middle-center | 48.7%, 50.7% | x 5.4–81.2% y 2.4–100.0% |
| `#AA8794` | 170, 135, 148 | 337.8° 20.7% 66.7% | gray | 0.89% | character — detail / shading | middle-center | 52.0%, 60.6% | x 7.4–81.2% y 3.8–100.0% |
| `#77646B` | 119, 100, 107 | 338.1° 16.5% 46.8% | gray | 0.86% | character — detail / shading | middle-center | 51.6%, 50.5% | x 6.7–81.2% y 3.8–97.6% |
| `#BBB0B4` | 187, 176, 180 | 336.2° 5.9% 73.4% | silver | 0.82% | character — detail / shading | middle-center | 50.2%, 61.4% | x 7.4–79.2% y 4.2–100.0% |
| `#D9D4D7` | 217, 212, 215 | 327.8° 2.3% 85.1% | silver | 0.77% | highlight — light | middle-center | 52.7%, 62.3% | x 8.1–85.9% y 3.8–99.5% |

Background key(s): `#FD62A3` (41.66%, background — dominant)

### v2_logo-v3.png — Dream Girl / Logo — B&W bunny mark

Distinct colors (≥0.1%): **181** · raw unique: 23,063

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#E8E8E5` | 232, 232, 229 | 54.8° 1.3% 91.2% | beige | 28.84% | character — main | middle-center | 65.7%, 40.2% | x 13.4–100.0% y 0.0–100.0% |
| `#E2E0DD` | 226, 224, 221 | 35.2° 2.2% 88.8% | beige | 23.7% | background | middle-left | 28.9%, 43.3% | x 0.0–100.0% y 0.0–100.0% |
| `#EFF0EE` | 239, 240, 238 | 96.0° 0.8% 94.1% | lavender | 13.63% | character — main | middle-right | 78.9%, 47.0% | x 13.4–100.0% y 14.2–100.0% |
| `#D9D7D4` | 217, 215, 212 | 33.7° 2.2% 85.2% | silver | 10.91% | character — main | bottom-left | 24.4%, 77.8% | x 0.0–90.6% y 17.9–100.0% |
| `#F4A3C1` | 244, 163, 193 | 337.3° 33.2% 95.6% | light pink | 5.14% | character — main | middle-center | 51.6%, 51.0% | x 30.9–73.8% y 27.4–75.5% |
| `#040403` | 4, 4, 3 | 80.0° 17.1% 1.5% | black | 4.12% | character — main | middle-center | 48.9%, 57.3% | x 14.1–89.9% y 18.4–100.0% |
| `#CAC8C5` | 202, 200, 197 | 36.5° 2.6% 79.3% | silver | 3.99% | character — main | bottom-left | 23.0%, 83.0% | x 0.0–90.6% y 17.9–100.0% |
| `#FAFBF9` | 250, 251, 249 | 90.6° 0.9% 98.4% | white | 2.95% | highlight — light | middle-center | 61.1%, 42.4% | x 13.4–91.3% y 17.5–98.6% |
| `#2B2A28` | 43, 42, 40 | 41.8° 6.3% 16.7% | black | 1.77% | shading — dark | middle-center | 57.2%, 53.8% | x 14.1–89.9% y 17.9–99.5% |
| `#A09E9C` | 160, 158, 156 | 22.9° 2.3% 62.7% | gray | 1.73% | character — detail / shading | middle-center | 47.8%, 57.5% | x 14.1–90.6% y 17.9–100.0% |
| `#7D7B79` | 125, 123, 121 | 24.5° 2.6% 48.9% | gray | 1.63% | character — detail / shading | middle-center | 43.2%, 53.9% | x 14.1–89.9% y 17.9–100.0% |
| `#545251` | 84, 82, 81 | 23.6° 3.7% 33.0% | gray | 1.59% | character — detail / shading | middle-center | 53.2%, 56.1% | x 14.1–89.9% y 17.9–100.0% |

Background key(s): `#E2E0DD` (23.7%, background)

### v2_logo-v4.png — Dream Girl / Logo — gold emblem

Distinct colors (≥0.1%): **250** · raw unique: 167,628

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#040417` | 4, 4, 23 | 238.1° 83.4% 8.9% | black | 26.47% | character — main | middle-center | 51.1%, 39.4% | x 0.0–100.0% y 0.0–100.0% |
| `#C8A76A` | 200, 167, 106 | 39.1° 47.0% 78.5% | tan | 11.41% | background | middle-center | 48.1%, 59.5% | x 0.0–100.0% y 1.4–100.0% |
| `#11122B` | 17, 18, 43 | 238.0° 60.1% 17.0% | black | 9.42% | character — main | middle-center | 50.7%, 53.5% | x 1.3–100.0% y 0.0–100.0% |
| `#E1C282` | 225, 194, 130 | 40.7° 42.2% 88.1% | tan | 9.08% | character — main | middle-center | 49.3%, 56.0% | x 0.0–100.0% y 1.4–100.0% |
| `#9F8559` | 159, 133, 89 | 37.9° 44.3% 62.4% | gray | 7.43% | character — main | middle-center | 50.4%, 55.0% | x 0.0–100.0% y 1.4–99.5% |
| `#202642` | 32, 38, 66 | 229.4° 51.0% 25.9% | midnight blue | 7.38% | character — main | middle-center | 49.0%, 58.8% | x 1.3–99.3% y 4.2–98.1% |
| `#746349` | 116, 99, 73 | 35.9° 36.9% 45.4% | gray | 6.58% | character — main | middle-center | 49.8%, 53.5% | x 0.0–100.0% y 1.4–100.0% |
| `#473B2F` | 71, 59, 47 | 29.6° 33.7% 28.0% | midnight blue | 6.09% | character — main | middle-center | 50.4%, 49.9% | x 0.0–100.0% y 1.4–100.0% |
| `#F3E0A7` | 243, 224, 167 | 44.5° 31.3% 95.5% | peach | 5.72% | character — main | middle-center | 47.7%, 51.6% | x 0.0–100.0% y 1.4–99.5% |
| `#FBF5F2` | 251, 245, 242 | 24.8° 3.5% 98.3% | white | 4.82% | character — main | top-center | 48.2%, 30.2% | x 6.7–96.6% y 2.4–75.9% |
| `#91500E` | 145, 80, 14 | 30.1° 90.2% 56.9% | brown | 2.96% | accent / effects | middle-center | 57.7%, 63.2% | x 7.4–98.7% y 2.4–99.5% |
| `#CE8C22` | 206, 140, 34 | 36.9° 83.5% 80.6% | orange | 2.63% | accent / effects | middle-center | 48.7%, 52.1% | x 23.5–93.3% y 5.7–87.7% |

Background key(s): `#C8A76A` (11.41%, background)

### v2_luna.png — Sailor Moon / Luna

Distinct colors (≥0.1%): **223** · raw unique: 150,259

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#F9F4D6` | 249, 244, 214 | 51.6° 14.1% 97.5% | beige | 17.2% | character — main | middle-center | 39.6%, 43.7% | x 0.0–100.0% y 9.0–96.7% |
| `#0C126E` | 12, 18, 110 | 235.9° 89.5% 43.1% | midnight blue | 16.03% | background | top-center | 50.0%, 32.4% | x 0.0–100.0% y 0.0–100.0% |
| `#0D25AD` | 13, 37, 173 | 230.8° 92.5% 67.7% | navy | 12.24% | character — main | top-center | 58.6%, 25.5% | x 0.0–100.0% y 6.6–76.9% |
| `#205BDB` | 32, 91, 219 | 221.3° 85.2% 86.0% | royal blue | 10.71% | character — main | middle-center | 56.3%, 38.2% | x 0.0–100.0% y 0.5–100.0% |
| `#F5C1ED` | 245, 193, 237 | 309.3° 21.3% 96.0% | pink | 9.69% | character — main | bottom-center | 51.5%, 75.3% | x 0.0–100.0% y 17.0–100.0% |
| `#5E92EF` | 94, 146, 239 | 218.7° 60.6% 93.7% | royal blue | 6.85% | character — main | middle-center | 51.8%, 54.2% | x 0.0–100.0% y 3.8–94.8% |
| `#143B91` | 20, 59, 145 | 221.2° 85.9% 56.8% | midnight blue | 6.62% | character — main | bottom-center | 49.9%, 83.7% | x 0.7–100.0% y 0.5–100.0% |
| `#A7A5EE` | 167, 165, 238 | 242.3° 30.7% 93.2% | sky blue | 6.16% | character — main | middle-center | 50.0%, 66.2% | x 0.0–100.0% y 16.5–96.7% |
| `#110F34` | 17, 15, 52 | 242.9° 71.6% 20.6% | black | 5.91% | character — main | bottom-center | 48.6%, 79.0% | x 4.7–98.7% y 38.7–99.1% |
| `#D0B2A7` | 208, 178, 167 | 15.7° 19.5% 81.6% | tan | 4.55% | character — main | middle-center | 47.7%, 54.0% | x 8.1–99.3% y 8.5–100.0% |
| `#927490` | 146, 116, 144 | 303.1° 20.3% 57.2% | gray | 3.14% | character — main | middle-center | 49.3%, 59.2% | x 8.1–98.7% y 8.5–100.0% |
| `#D40D3C` | 212, 13, 60 | 345.7° 93.9% 83.1% | crimson | 0.9% | accent / effects | middle-center | 51.6%, 53.5% | x 32.2–64.4% y 27.8–66.0% |

Background key(s): `#0C126E` (16.03%, background)

### v2_my-melody.png — Sanrio / My Melody

Distinct colors (≥0.1%): **218** · raw unique: 46,044

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#FEC6F6` | 254, 198, 246 | 307.7° 21.7% 99.4% | lavender | 37.84% | background — dominant | middle-center | 48.0%, 52.2% | x 0.0–100.0% y 0.0–100.0% |
| `#FC90BA` | 252, 144, 186 | 336.7° 43.0% 98.9% | light pink | 15.3% | character — main | middle-center | 51.0%, 40.4% | x 20.1–83.9% y 7.1–96.7% |
| `#FDDAFD` | 253, 218, 253 | 301.0° 14.1% 99.3% | lavender | 14.43% | character — main | middle-center | 52.4%, 42.2% | x 4.0–98.0% y 6.1–97.2% |
| `#FEFDFE` | 254, 253, 254 | 305.0° 0.4% 99.7% | white | 14.41% | character — main | middle-center | 50.2%, 56.0% | x 4.7–97.3% y 6.6–97.2% |
| `#FBEBF6` | 251, 235, 246 | 320.3° 6.7% 98.6% | lavender | 6.98% | character — main | middle-center | 52.1%, 50.2% | x 4.0–97.3% y 6.6–96.7% |
| `#3C0406` | 60, 4, 6 | 358.8° 92.6% 23.6% | black | 3.0% | character — main | middle-center | 51.1%, 55.7% | x 12.8–85.9% y 14.2–88.7% |
| `#C08F98` | 192, 143, 152 | 349.0° 25.6% 75.3% | tan | 1.54% | character — detail / shading | middle-center | 49.9%, 60.4% | x 12.1–85.9% y 13.7–89.2% |
| `#81454B` | 129, 69, 75 | 353.4° 46.8% 50.5% | brown | 1.53% | character — detail / shading | middle-center | 51.9%, 61.1% | x 12.1–85.9% y 14.6–89.2% |
| `#E1C5C3` | 225, 197, 195 | 3.4° 13.3% 88.3% | pink | 1.52% | character — detail / shading | middle-center | 52.0%, 66.3% | x 12.8–85.9% y 7.1–96.7% |
| `#602428` | 96, 36, 40 | 355.4° 62.9% 37.8% | maroon | 1.47% | accent / effects | middle-center | 51.2%, 56.8% | x 12.8–85.9% y 14.2–88.7% |
| `#A06870` | 160, 104, 112 | 351.7° 35.0% 62.8% | gray | 1.4% | character — detail / shading | middle-center | 51.7%, 58.2% | x 14.1–85.9% y 13.7–89.2% |
| `#F64A82` | 246, 74, 130 | 340.3° 70.0% 96.4% | salmon | 0.58% | accent / effects | middle-center | 42.2%, 34.8% | x 13.4–84.6% y 20.3–75.0% |

Background key(s): `#FEC6F6` (37.84%, background — dominant)

### v2_naruto.png — Naruto / Naruto Uzumaki

Distinct colors (≥0.1%): **252** · raw unique: 221,471

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#325A8C` | 50, 90, 140 | 213.1° 64.5% 54.9% | teal | 19.16% | character — main | middle-center | 50.3%, 50.9% | x 0.0–100.0% y 0.0–100.0% |
| `#1F3756` | 31, 55, 86 | 214.5° 63.4% 33.8% | midnight blue | 13.72% | background — scene (busy) | middle-center | 47.3%, 39.4% | x 0.0–100.0% y 0.0–100.0% |
| `#080C14` | 8, 12, 20 | 222.0° 57.1% 7.7% | black | 13.23% | character — main | middle-center | 46.6%, 46.9% | x 0.0–100.0% y 0.0–100.0% |
| `#3283C8` | 50, 131, 200 | 207.8° 74.9% 78.3% | royal blue | 10.5% | character — main | middle-center | 49.8%, 61.6% | x 0.0–100.0% y 3.3–100.0% |
| `#61240A` | 97, 36, 10 | 17.6° 89.5% 38.1% | maroon | 7.72% | character — main | middle-center | 55.3%, 53.9% | x 8.7–84.6% y 0.0–94.8% |
| `#26D5F6` | 38, 213, 246 | 189.4° 84.5% 96.3% | turquoise | 6.93% | character — main | bottom-center | 58.0%, 79.3% | x 0.0–100.0% y 20.3–100.0% |
| `#EDF0F5` | 237, 240, 245 | 220.6° 3.4% 96.2% | lavender | 6.36% | character — main | middle-center | 47.5%, 43.9% | x 0.7–99.3% y 4.2–88.7% |
| `#F7A76E` | 247, 167, 110 | 25.2° 55.5% 96.7% | salmon | 5.97% | character — main | middle-center | 55.3%, 59.5% | x 10.1–77.2% y 0.0–94.3% |
| `#7DE3F4` | 125, 227, 244 | 188.6° 48.6% 95.6% | sky blue | 5.08% | character — main | middle-center | 52.1%, 60.5% | x 0.0–100.0% y 5.7–100.0% |
| `#F7F48F` | 247, 244, 143 | 58.5° 42.2% 96.9% | khaki | 4.07% | character — detail / shading | top-center | 38.7%, 13.9% | x 20.1–74.5% y 0.9–93.9% |
| `#B17237` | 177, 114, 55 | 28.8° 68.8% 69.4% | brown | 4.04% | character — main | top-center | 49.9%, 29.2% | x 9.4–81.2% y 0.0–94.8% |
| `#A19DA8` | 161, 157, 168 | 261.9° 6.5% 65.8% | silver | 3.21% | character — main | middle-center | 50.3%, 42.0% | x 0.0–100.0% y 3.8–100.0% |

Background key(s): `#1F3756` (13.72%, background — scene (busy))

### v2_piccolo.png — Dragon Ball Z / Piccolo

Distinct colors (≥0.1%): **227** · raw unique: 178,465

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#1C3047` | 28, 48, 71 | 212.3° 61.0% 27.8% | midnight blue | 20.31% | background — scene (busy) | middle-center | 49.4%, 48.6% | x 0.0–100.0% y 0.0–100.0% |
| `#70ADC7` | 112, 173, 199 | 197.7° 43.6% 78.0% | sky blue | 13.67% | character — main | middle-center | 50.3%, 61.8% | x 0.0–100.0% y 0.0–97.2% |
| `#F8F7E6` | 248, 247, 230 | 55.4° 7.4% 97.3% | beige | 13.57% | character — main | top-center | 50.5%, 33.2% | x 0.0–99.3% y 0.0–100.0% |
| `#227999` | 34, 121, 153 | 196.1° 77.8% 60.0% | teal | 9.0% | character — main | middle-center | 50.5%, 38.8% | x 0.0–100.0% y 0.0–96.7% |
| `#165174` | 22, 81, 116 | 202.0° 81.2% 45.3% | teal | 8.13% | character — main | middle-center | 46.3%, 33.8% | x 0.0–100.0% y 0.0–100.0% |
| `#6B1111` | 107, 17, 17 | 359.5° 84.5% 41.8% | maroon | 6.86% | character — main | bottom-center | 51.0%, 66.9% | x 5.4–100.0% y 28.8–91.5% |
| `#F0D19C` | 240, 209, 156 | 37.3° 34.9% 94.3% | khaki | 6.42% | character — main | top-center | 48.9%, 24.9% | x 0.0–100.0% y 0.0–100.0% |
| `#0C0815` | 12, 8, 21 | 256.8° 62.0% 8.3% | black | 6.39% | character — main | middle-center | 50.6%, 59.6% | x 8.1–84.6% y 17.5–100.0% |
| `#5A5B56` | 90, 91, 86 | 73.6° 5.7% 35.6% | gray | 5.2% | character — main | middle-center | 50.6%, 65.6% | x 0.0–100.0% y 17.0–100.0% |
| `#BB7478` | 187, 116, 120 | 356.9° 37.9% 73.2% | gray | 4.88% | character — main | bottom-center | 56.9%, 76.5% | x 0.0–100.0% y 17.0–100.0% |
| `#BC1F18` | 188, 31, 24 | 2.7° 87.5% 73.9% | brown | 3.0% | character — main | middle-center | 49.9%, 65.4% | x 2.0–99.3% y 28.3–88.2% |
| `#E98AD9` | 233, 138, 217 | 310.1° 40.6% 91.3% | violet | 2.56% | character — detail / shading | bottom-center | 44.2%, 71.1% | x 0.0–86.6% y 16.5–100.0% |

Background key(s): `#1C3047` (20.31%, background — scene (busy))

### v2_quickie-v2.png — Dream Girl / Quickie Mart storefront (dusk)

Distinct colors (≥0.1%): **241** · raw unique: 109,861

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#73079F` | 115, 7, 159 | 282.5° 95.3% 62.4% | purple | 21.49% | background | top-center | 50.8%, 11.5% | x 0.0–100.0% y 0.0–52.4% |
| `#CB10E8` | 203, 16, 232 | 292.0° 93.1% 91.1% | magenta | 13.05% | character — main | top-center | 48.1%, 32.7% | x 0.0–100.0% y 23.1–50.0% |
| `#071925` | 7, 25, 37 | 203.8° 81.0% 14.6% | black | 11.93% | background | bottom-center | 61.3%, 72.2% | x 0.0–100.0% y 23.6–100.0% |
| `#06C4F0` | 6, 196, 240 | 191.4° 97.4% 94.1% | cyan | 10.56% | character — main | bottom-center | 50.0%, 70.8% | x 0.0–100.0% y 48.1–100.0% |
| `#F687C7` | 246, 135, 199 | 325.2° 45.0% 96.3% | hot pink | 9.35% | character — main | middle-center | 50.3%, 57.9% | x 0.0–100.0% y 39.6–96.2% |
| `#F2F4ED` | 242, 244, 237 | 73.0° 2.7% 95.5% | beige | 8.69% | character — main | bottom-center | 49.7%, 80.6% | x 0.0–96.6% y 40.1–98.1% |
| `#EF40E9` | 239, 64, 233 | 302.0° 73.4% 93.7% | violet | 6.33% | character — main | middle-center | 45.1%, 43.6% | x 0.0–100.0% y 37.3–55.7% |
| `#F2C15E` | 242, 193, 94 | 40.1° 61.1% 94.7% | tan | 5.64% | accent / effects | bottom-center | 44.0%, 89.1% | x 3.4–91.9% y 74.1–100.0% |
| `#A30DC4` | 163, 13, 196 | 289.0° 93.6% 77.0% | purple | 4.82% | character — main | top-center | 39.6%, 22.1% | x 0.0–99.3% y 14.2–52.4% |
| `#33425B` | 51, 66, 91 | 217.7° 43.8% 35.6% | midnight blue | 2.73% | character — detail / shading | bottom-center | 44.0%, 67.1% | x 0.0–100.0% y 23.1–100.0% |
| `#8E6B7D` | 142, 107, 125 | 328.7° 24.7% 55.7% | gray | 2.72% | character — detail / shading | bottom-center | 47.7%, 68.2% | x 0.0–100.0% y 39.2–100.0% |
| `#7DC0CF` | 125, 192, 207 | 191.2° 39.9% 81.3% | sky blue | 2.7% | character — detail / shading | bottom-center | 53.9%, 82.1% | x 0.0–97.3% y 39.6–98.6% |

Background key(s): `#73079F` (21.49%, background); `#071925` (11.93%, background)

### v2_quickie-v3.png — Dream Girl / Quickie Mart sign tower (sunset)

Distinct colors (≥0.1%): **247** · raw unique: 93,938

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#F854B7` | 248, 84, 183 | 323.8° 66.1% 97.3% | hot pink | 20.89% | background | top-center | 41.2%, 17.4% | x 0.0–100.0% y 0.0–97.6% |
| `#F89AC0` | 248, 154, 192 | 336.0° 37.8% 97.3% | light pink | 19.46% | character — main | bottom-center | 52.8%, 67.9% | x 0.0–100.0% y 4.7–96.7% |
| `#060304` | 6, 3, 4 | 342.7° 43.9% 2.4% | black | 17.41% | character — main | middle-center | 59.7%, 58.3% | x 0.0–100.0% y 2.8–100.0% |
| `#F975BE` | 249, 117, 190 | 326.9° 52.8% 97.5% | hot pink | 15.31% | character — main | middle-center | 46.6%, 40.4% | x 0.0–100.0% y 2.4–97.6% |
| `#7B4E5C` | 123, 78, 92 | 340.7° 36.5% 48.2% | gray | 5.04% | character — main | bottom-center | 52.9%, 69.6% | x 0.0–100.0% y 2.4–100.0% |
| `#432731` | 67, 39, 49 | 339.9° 41.8% 26.4% | midnight blue | 4.76% | character — main | middle-center | 59.2%, 59.8% | x 0.0–100.0% y 2.4–100.0% |
| `#B68094` | 182, 128, 148 | 338.1° 29.6% 71.3% | gray | 3.81% | character — main | middle-center | 46.5%, 66.5% | x 0.0–100.0% y 4.7–100.0% |
| `#F9C7A2` | 249, 199, 162 | 25.5° 34.9% 97.6% | peach | 3.51% | character — detail / shading | bottom-center | 42.2%, 86.4% | x 0.0–100.0% y 77.8–100.0% |
| `#FDFCFD` | 253, 252, 253 | 311.9° 0.3% 99.2% | white | 3.48% | character — main | middle-center | 45.9%, 46.2% | x 6.0–88.6% y 4.7–100.0% |
| `#C04385` | 192, 67, 133 | 328.6° 65.0% 75.4% | deep pink | 2.59% | accent / effects | top-center | 55.7%, 29.5% | x 4.7–100.0% y 2.4–98.1% |
| `#F2BDE0` | 242, 189, 224 | 320.4° 21.8% 94.8% | pink | 2.28% | character — detail / shading | bottom-center | 46.8%, 72.4% | x 0.7–98.7% y 4.7–100.0% |
| `#06C0BF` | 6, 192, 191 | 179.9° 97.0% 75.2% | turquoise | 1.46% | accent / effects | middle-center | 51.6%, 60.6% | x 28.9–58.4% y 50.5–92.9% |

Background key(s): `#F854B7` (20.89%, background)

### v2_rukia.png — Bleach / Rukia Kuchiki

Distinct colors (≥0.1%): **241** · raw unique: 100,083

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#7FCDF4` | 127, 205, 244 | 199.7° 48.0% 95.6% | sky blue | 22.73% | background — scene (busy) | middle-center | 66.3%, 39.9% | x 0.0–100.0% y 0.0–97.6% |
| `#F5FBFC` | 245, 251, 252 | 190.8° 2.8% 98.9% | white | 14.7% | character — main | bottom-center | 49.9%, 69.6% | x 0.0–100.0% y 0.0–100.0% |
| `#85ACDA` | 133, 172, 218 | 212.7° 39.2% 85.6% | sky blue | 11.34% | character — main | middle-center | 48.3%, 66.6% | x 0.0–99.3% y 3.8–100.0% |
| `#6E98C8` | 110, 152, 200 | 211.8° 45.1% 78.4% | sky blue | 9.57% | character — main | bottom-center | 36.1%, 80.9% | x 0.0–85.2% y 4.2–100.0% |
| `#020303` | 2, 3, 3 | 179.5° 30.9% 1.1% | black | 8.43% | character — main | top-center | 52.9%, 22.9% | x 1.3–79.2% y 7.5–96.7% |
| `#B9E3F3` | 185, 227, 243 | 196.8° 23.9% 95.3% | lavender | 7.69% | character — main | middle-center | 61.7%, 53.8% | x 0.0–100.0% y 0.0–100.0% |
| `#3385D5` | 51, 133, 213 | 209.5° 76.2% 83.5% | royal blue | 7.56% | accent / effects | top-left | 17.1%, 9.9% | x 0.0–81.2% y 0.0–49.1% |
| `#5BACE5` | 91, 172, 229 | 204.5° 60.4% 89.7% | sky blue | 5.98% | character — main | top-left | 26.5%, 24.9% | x 0.0–83.2% y 0.0–88.7% |
| `#647F9B` | 100, 127, 155 | 211.0° 35.3% 60.9% | gray | 3.78% | character — main | bottom-center | 59.9%, 67.4% | x 2.0–87.2% y 6.1–100.0% |
| `#475D7A` | 71, 93, 122 | 213.7° 41.8% 47.7% | gray | 3.4% | character — main | bottom-center | 45.4%, 70.1% | x 0.7–87.2% y 6.1–100.0% |
| `#D1B0A4` | 209, 176, 164 | 15.5° 21.6% 82.1% | tan | 3.15% | character — main | middle-center | 62.4%, 42.2% | x 0.7–87.9% y 16.0–100.0% |
| `#2E3441` | 46, 52, 65 | 219.8° 29.7% 25.6% | midnight blue | 1.67% | shading — dark | middle-center | 48.3%, 50.6% | x 1.3–83.2% y 7.1–100.0% |

Background key(s): `#7FCDF4` (22.73%, background — scene (busy))

### v2_sailor-mars.png — Sailor Moon / Sailor Mars

Distinct colors (≥0.1%): **241** · raw unique: 219,730

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#322739` | 50, 39, 57 | 274.5° 31.7% 22.5% | midnight blue | 23.3% | background | middle-center | 48.0%, 62.4% | x 0.0–100.0% y 0.0–100.0% |
| `#C13230` | 193, 50, 48 | 0.8° 75.2% 75.6% | brown | 13.72% | character — main | top-center | 49.2%, 24.8% | x 0.0–100.0% y 0.0–95.3% |
| `#633B50` | 99, 59, 80 | 328.8° 40.4% 39.0% | brown | 11.71% | character — main | middle-center | 43.2%, 43.4% | x 0.0–100.0% y 0.0–99.5% |
| `#5D2120` | 93, 33, 32 | 0.8° 65.4% 36.6% | maroon | 8.32% | character — main | middle-center | 56.6%, 46.1% | x 0.0–100.0% y 0.9–100.0% |
| `#250F15` | 37, 15, 21 | 343.3° 59.7% 14.4% | black | 7.82% | character — main | middle-center | 50.4%, 50.4% | x 0.0–100.0% y 20.8–100.0% |
| `#F3A551` | 243, 165, 81 | 31.2° 66.6% 95.2% | coral | 7.02% | character — main | top-center | 57.9%, 31.2% | x 0.0–100.0% y 2.4–93.4% |
| `#FAE266` | 250, 226, 102 | 50.0° 59.2% 98.2% | khaki | 5.78% | character — main | middle-center | 53.1%, 42.2% | x 0.0–100.0% y 9.0–92.9% |
| `#E66E31` | 230, 110, 49 | 20.0° 78.5% 90.3% | coral | 5.71% | character — main | middle-center | 49.5%, 42.0% | x 0.0–100.0% y 1.9–93.4% |
| `#B69298` | 182, 146, 152 | 350.5° 19.4% 71.2% | tan | 5.63% | character — main | bottom-center | 52.2%, 74.0% | x 0.0–100.0% y 33.0–98.1% |
| `#807178` | 128, 113, 120 | 333.2° 12.1% 50.4% | gray | 5.52% | character — main | bottom-center | 49.5%, 80.1% | x 0.0–100.0% y 23.1–98.1% |
| `#F4D7B7` | 244, 215, 183 | 31.5° 25.3% 95.9% | peach | 3.12% | character — main | bottom-center | 48.5%, 79.4% | x 2.7–98.0% y 40.6–98.1% |
| `#B18445` | 177, 132, 69 | 34.9° 61.3% 69.6% | gray | 2.34% | accent / effects | middle-center | 51.8%, 47.5% | x 0.0–100.0% y 3.3–95.8% |

Background key(s): `#322739` (23.3%, background)

### v2_sailor-moon.png — Sailor Moon / Sailor Moon

Distinct colors (≥0.1%): **227** · raw unique: 132,701

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#F902A8` | 249, 2, 168 | 319.7° 99.0% 97.5% | deep pink | 38.08% | background — dominant | middle-center | 52.0%, 42.6% | x 0.0–100.0% y 0.0–100.0% |
| `#F6F8F7` | 246, 248, 247 | 144.7° 1.0% 97.4% | white | 16.97% | character — main | middle-center | 45.3%, 37.1% | x 3.4–96.6% y 1.9–100.0% |
| `#043AD5` | 4, 58, 213 | 224.5° 98.2% 83.5% | blue | 9.18% | character — main | bottom-center | 52.8%, 83.3% | x 20.8–83.2% y 22.6–100.0% |
| `#F5EE0A` | 245, 238, 10 | 58.4° 95.8% 95.9% | yellow | 7.38% | character — main | middle-center | 51.4%, 46.7% | x 0.0–100.0% y 7.5–96.2% |
| `#06081B` | 6, 8, 27 | 234.8° 77.8% 10.7% | black | 6.44% | character — main | bottom-center | 43.8%, 80.1% | x 0.7–99.3% y 9.4–100.0% |
| `#5D2626` | 93, 38, 38 | 0.2° 59.0% 36.7% | maroon | 4.08% | character — main | middle-center | 52.5%, 56.4% | x 0.0–100.0% y 7.1–100.0% |
| `#D4ADB5` | 212, 173, 181 | 348.6° 18.4% 83.2% | silver | 4.04% | character — main | middle-center | 48.6%, 44.4% | x 1.3–97.3% y 1.4–100.0% |
| `#6DCDE5` | 109, 205, 229 | 192.4° 52.3% 90.0% | sky blue | 3.84% | character — main | middle-center | 49.7%, 54.3% | x 8.1–96.0% y 23.1–74.1% |
| `#A79A21` | 167, 154, 33 | 54.3° 80.0% 65.5% | olive | 2.84% | accent / effects | middle-center | 50.1%, 45.0% | x 0.0–100.0% y 7.1–96.7% |
| `#E61106` | 230, 17, 6 | 3.1° 97.5% 90.2% | red | 2.51% | accent / effects | middle-center | 51.2%, 58.7% | x 32.2–79.2% y 17.0–81.1% |
| `#747A7E` | 116, 122, 126 | 201.9° 8.3% 49.5% | gray | 2.41% | character — detail / shading | middle-center | 47.7%, 46.3% | x 0.7–97.3% y 6.1–100.0% |
| `#A60D6A` | 166, 13, 106 | 323.6° 92.3% 65.1% | purple | 2.23% | accent / effects | middle-center | 52.3%, 53.0% | x 0.0–100.0% y 7.1–100.0% |

Background key(s): `#F902A8` (38.08%, background — dominant)

### v2_sasuke.png — Naruto / Sasuke Uchiha

Distinct colors (≥0.1%): **245** · raw unique: 142,177

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#061227` | 6, 18, 39 | 217.7° 85.4% 15.5% | black | 25.99% | background — dominant | middle-center | 48.8%, 56.4% | x 0.0–100.0% y 0.0–100.0% |
| `#040407` | 4, 4, 7 | 240.2° 52.7% 2.9% | black | 20.55% | character — main | middle-center | 49.5%, 42.3% | x 3.4–94.6% y 0.0–100.0% |
| `#0B2C49` | 11, 44, 73 | 208.5° 84.5% 28.6% | midnight blue | 10.85% | character — main | middle-center | 45.2%, 42.4% | x 0.0–100.0% y 0.0–100.0% |
| `#104871` | 16, 72, 113 | 205.6° 85.7% 44.5% | midnight blue | 9.68% | character — main | middle-center | 52.0%, 42.3% | x 0.0–100.0% y 0.0–100.0% |
| `#136BA1` | 19, 107, 161 | 202.7° 88.3% 63.0% | teal | 7.88% | character — main | middle-center | 56.1%, 51.6% | x 0.0–100.0% y 0.0–100.0% |
| `#0F90D1` | 15, 144, 209 | 200.1° 92.8% 81.8% | royal blue | 7.44% | character — main | middle-center | 49.7%, 57.3% | x 0.0–96.0% y 0.0–100.0% |
| `#07AFF1` | 7, 175, 241 | 196.7° 97.3% 94.4% | cyan | 4.97% | character — main | middle-center | 51.1%, 46.0% | x 0.7–95.3% y 1.4–100.0% |
| `#0471F4` | 4, 113, 244 | 212.7° 98.3% 95.7% | royal blue | 3.86% | accent / effects | bottom-center | 49.5%, 90.5% | x 20.1–80.5% y 4.7–100.0% |
| `#DAF8F9` | 218, 248, 249 | 182.1° 12.4% 97.8% | lavender | 3.31% | character — main | middle-center | 51.9%, 40.1% | x 26.2–74.5% y 0.0–81.1% |
| `#20DCF5` | 32, 220, 245 | 187.1° 87.0% 96.2% | cyan | 3.13% | character — main | middle-center | 53.9%, 48.8% | x 9.4–93.3% y 0.0–89.6% |
| `#8CCCD9` | 140, 204, 217 | 190.3° 35.4% 85.0% | sky blue | 1.47% | character — detail / shading | middle-center | 52.0%, 46.6% | x 25.5–75.2% y 0.0–82.1% |
| `#CD0D15` | 205, 13, 21 | 357.6° 93.6% 80.2% | crimson | 0.87% | accent / effects | middle-center | 53.7%, 36.9% | x 31.5–72.5% y 30.2–72.2% |

Background key(s): `#061227` (25.99%, background — dominant)

### v2_spiral.png — Junji Ito / Uzumaki / Spiral

Distinct colors (≥0.1%): **241** · raw unique: 34,367

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#050505` | 5, 5, 5 | 170.6° 5.5% 2.1% | black | 27.33% | background — scene (busy) | middle-center | 48.3%, 52.6% | x 0.0–100.0% y 0.0–100.0% |
| `#FDFEFE` | 253, 254, 254 | 167.6° 0.2% 99.5% | white | 15.23% | character — main | middle-center | 51.2%, 55.8% | x 0.0–100.0% y 0.0–100.0% |
| `#1E2020` | 30, 32, 32 | 179.6° 4.9% 12.4% | black | 7.23% | character — main | middle-center | 49.6%, 42.9% | x 0.0–100.0% y 0.0–100.0% |
| `#383A3A` | 56, 58, 58 | 175.8° 3.2% 22.8% | midnight blue | 7.09% | character — main | middle-center | 48.9%, 44.2% | x 0.0–100.0% y 0.0–100.0% |
| `#535555` | 83, 85, 85 | 177.8° 2.5% 33.4% | gray | 6.54% | character — main | middle-center | 51.9%, 45.7% | x 0.0–100.0% y 0.0–100.0% |
| `#6D6F6F` | 109, 111, 111 | 180.6° 2.0% 43.4% | gray | 6.04% | character — main | middle-center | 52.3%, 47.0% | x 0.0–100.0% y 0.0–100.0% |
| `#868888` | 134, 136, 136 | 177.5° 1.7% 53.3% | gray | 5.79% | character — main | middle-center | 51.9%, 46.8% | x 0.0–100.0% y 0.0–100.0% |
| `#F3F5F4` | 243, 245, 244 | 164.6° 0.8% 96.0% | white | 5.67% | character — main | middle-center | 51.8%, 54.6% | x 0.0–100.0% y 0.0–100.0% |
| `#9FA1A1` | 159, 161, 161 | 177.2° 1.4% 63.2% | silver | 5.18% | character — main | middle-center | 50.2%, 47.3% | x 0.0–100.0% y 0.0–100.0% |
| `#B7B9B9` | 183, 185, 185 | 175.7° 1.2% 72.7% | silver | 4.96% | character — main | middle-center | 49.2%, 48.4% | x 0.0–100.0% y 0.0–100.0% |
| `#CDD0CF` | 205, 208, 207 | 175.0° 1.1% 81.4% | silver | 4.61% | character — main | middle-center | 50.4%, 48.5% | x 0.0–100.0% y 0.0–100.0% |
| `#E1E4E3` | 225, 228, 227 | 170.5° 0.9% 89.2% | lavender | 4.33% | character — main | middle-center | 48.1%, 50.3% | x 0.0–100.0% y 0.0–100.0% |

Background key(s): `#050505` (27.33%, background — scene (busy))

### v2_tammy-diary.png — Dream Girl / Tammy — diary / desk

Distinct colors (≥0.1%): **204** · raw unique: 69,120

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#FBE5E1` | 251, 229, 225 | 9.0° 10.2% 98.3% | beige | 46.57% | background — dominant | middle-center | 62.8%, 43.7% | x 0.0–100.0% y 0.0–100.0% |
| `#0B0C0C` | 11, 12, 12 | 171.8° 14.1% 4.9% | black | 12.18% | character — main | middle-center | 36.4%, 62.0% | x 1.3–93.3% y 10.8–95.8% |
| `#1B1D1E` | 27, 29, 30 | 201.5° 10.8% 11.8% | black | 11.63% | character — main | middle-center | 39.6%, 60.1% | x 1.3–100.0% y 10.8–96.2% |
| `#A47E73` | 164, 126, 115 | 13.5° 30.1% 64.3% | gray | 9.5% | character — main | middle-center | 38.2%, 65.2% | x 0.7–100.0% y 7.1–97.2% |
| `#224279` | 34, 66, 121 | 217.5° 72.0% 47.4% | midnight blue | 4.51% | character — main | top-center | 36.5%, 26.8% | x 0.7–61.7% y 7.1–67.0% |
| `#122449` | 18, 36, 73 | 220.2° 75.2% 28.7% | midnight blue | 3.21% | character — main | middle-left | 30.7%, 38.5% | x 0.7–61.7% y 7.1–68.4% |
| `#73615F` | 115, 97, 95 | 5.6° 17.0% 45.0% | gray | 2.82% | character — detail / shading | middle-center | 39.9%, 53.9% | x 0.0–100.0% y 6.6–96.2% |
| `#FDF7F5` | 253, 247, 245 | 13.0° 3.3% 99.4% | white | 2.58% | highlight — light | middle-center | 51.5%, 53.5% | x 0.0–100.0% y 6.1–97.2% |
| `#473F40` | 71, 63, 64 | 356.7° 11.2% 28.0% | midnight blue | 2.3% | character — detail / shading | middle-center | 44.6%, 50.4% | x 0.7–100.0% y 7.1–96.2% |
| `#A69896` | 166, 152, 150 | 5.4° 9.7% 65.2% | gray | 1.63% | character — detail / shading | middle-center | 42.3%, 55.2% | x 0.0–100.0% y 6.6–97.2% |
| `#C6B5B6` | 198, 181, 182 | 357.3° 8.5% 77.7% | silver | 1.6% | character — detail / shading | middle-center | 38.9%, 50.0% | x 0.0–100.0% y 6.6–97.2% |
| `#DDCECF` | 221, 206, 207 | 358.1° 6.8% 86.8% | silver | 1.46% | highlight — light | middle-center | 44.5%, 48.8% | x 0.0–100.0% y 6.6–97.2% |

Background key(s): `#FBE5E1` (46.57%, background — dominant)

### v2_tammy-poster.png — Dream Girl / Tammy — room / tablet

Distinct colors (≥0.1%): **205** · raw unique: 74,171

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#F8E8E2` | 248, 232, 226 | 14.3° 8.8% 97.4% | beige | 49.41% | background — dominant | middle-center | 62.2%, 44.3% | x 0.0–100.0% y 0.0–100.0% |
| `#1D1D1F` | 29, 29, 31 | 231.0° 6.4% 12.0% | black | 12.26% | character — main | middle-center | 38.3%, 59.3% | x 0.7–100.0% y 7.1–96.2% |
| `#0B0B0C` | 11, 11, 12 | 209.0° 12.1% 4.8% | black | 11.42% | character — main | middle-center | 38.0%, 63.0% | x 2.0–94.0% y 17.9–95.3% |
| `#A47B6D` | 164, 123, 109 | 15.4° 33.4% 64.2% | gray | 7.72% | character — main | bottom-center | 37.0%, 67.5% | x 2.7–94.0% y 12.3–95.8% |
| `#24427F` | 36, 66, 127 | 220.0° 71.9% 49.6% | midnight blue | 3.87% | character — main | top-center | 34.4%, 28.0% | x 1.3–62.4% y 7.1–67.5% |
| `#152851` | 21, 40, 81 | 220.8° 74.2% 31.7% | midnight blue | 3.77% | character — main | middle-left | 33.0%, 36.3% | x 0.7–64.4% y 7.1–67.5% |
| `#735C5A` | 115, 92, 90 | 5.4° 21.8% 45.3% | gray | 2.74% | character — detail / shading | middle-center | 40.7%, 55.1% | x 0.0–100.0% y 6.6–95.8% |
| `#483D3E` | 72, 61, 62 | 352.5° 15.7% 28.2% | midnight blue | 2.47% | character — detail / shading | middle-center | 42.8%, 51.7% | x 0.0–100.0% y 6.6–96.7% |
| `#B79084` | 183, 144, 132 | 14.1° 27.5% 71.6% | tan | 1.95% | character — detail / shading | middle-center | 39.5%, 51.4% | x 0.7–96.6% y 6.6–97.2% |
| `#B7AAA9` | 183, 170, 169 | 7.0° 7.7% 71.7% | silver | 1.72% | character — detail / shading | middle-center | 40.0%, 53.4% | x 0.0–100.0% y 6.6–97.2% |
| `#D8C9C8` | 216, 201, 200 | 1.1° 7.4% 84.8% | silver | 1.6% | character — detail / shading | middle-center | 40.9%, 45.7% | x 0.0–100.0% y 6.1–97.2% |
| `#878083` | 135, 128, 131 | 332.5° 5.0% 52.8% | gray | 1.08% | character — detail / shading | middle-center | 47.8%, 52.4% | x 0.0–100.0% y 6.6–97.2% |

Background key(s): `#F8E8E2` (49.41%, background — dominant)

### v2_tomie.png — Junji Ito / Tomie

Distinct colors (≥0.1%): **216** · raw unique: 16,475

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#030403` | 3, 4, 3 | 132.8° 6.5% 1.4% | black | 47.15% | background — dominant | middle-center | 50.0%, 56.8% | x 0.0–100.0% y 0.0–100.0% |
| `#191A1A` | 25, 26, 26 | 144.6° 3.2% 10.3% | black | 8.48% | character — main | middle-center | 50.6%, 55.8% | x 0.0–100.0% y 0.0–100.0% |
| `#FCFCFC` | 252, 252, 252 | 116.8° 0.0% 99.0% | white | 7.9% | character — main | top-center | 51.0%, 22.6% | x 0.0–100.0% y 0.0–97.2% |
| `#323332` | 50, 51, 50 | 146.6° 2.0% 19.9% | midnight blue | 6.99% | character — main | middle-center | 50.8%, 52.6% | x 0.0–100.0% y 0.0–100.0% |
| `#4A4B4B` | 74, 75, 75 | 149.8° 1.4% 29.6% | midnight blue | 5.77% | character — main | middle-center | 50.3%, 50.6% | x 0.0–100.0% y 0.0–100.0% |
| `#636463` | 99, 100, 99 | 146.0° 1.2% 39.2% | gray | 4.79% | character — main | middle-center | 49.5%, 50.7% | x 0.0–100.0% y 0.0–100.0% |
| `#7A7B7A` | 122, 123, 122 | 148.9° 1.0% 48.3% | gray | 4.24% | character — main | middle-center | 49.0%, 51.0% | x 0.0–100.0% y 0.0–100.0% |
| `#919291` | 145, 146, 145 | 145.2° 0.8% 57.2% | gray | 3.72% | character — main | middle-center | 48.5%, 47.3% | x 0.0–100.0% y 0.5–100.0% |
| `#C0C1C0` | 192, 193, 192 | 143.4° 0.5% 75.5% | silver | 2.9% | character — detail / shading | middle-center | 51.0%, 38.0% | x 0.0–100.0% y 0.0–100.0% |
| `#A8A9A8` | 168, 169, 168 | 147.0° 0.7% 66.3% | silver | 2.89% | character — detail / shading | middle-center | 47.0%, 42.4% | x 0.0–100.0% y 0.0–100.0% |
| `#D6D6D6` | 214, 214, 214 | 144.4° 0.4% 84.1% | silver | 2.68% | character — detail / shading | top-center | 47.4%, 29.4% | x 0.0–100.0% y 0.0–100.0% |
| `#EAEBEA` | 234, 235, 234 | 133.9° 0.2% 92.0% | lavender | 2.5% | highlight — light | top-center | 52.5%, 26.8% | x 0.0–100.0% y 0.0–97.6% |

Background key(s): `#030403` (47.15%, background — dominant)

### v2_vegeta.png — Dragon Ball Z / Vegeta

Distinct colors (≥0.1%): **227** · raw unique: 181,437

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#160B0D` | 22, 11, 13 | 348.7° 51.9% 8.7% | black | 18.16% | background | bottom-center | 48.8%, 76.2% | x 0.0–100.0% y 14.2–100.0% |
| `#21226F` | 33, 34, 111 | 239.5° 69.9% 43.4% | midnight blue | 15.35% | character — detail / shading | top-center | 51.8%, 14.4% | x 0.0–96.6% y 0.0–74.5% |
| `#C24271` | 194, 66, 113 | 337.9° 66.3% 76.2% | crimson | 12.77% | character — main | middle-center | 47.7%, 33.5% | x 0.0–100.0% y 0.0–93.9% |
| `#EC634E` | 236, 99, 78 | 8.0° 67.1% 92.5% | coral | 12.58% | character — main | middle-center | 48.8%, 54.1% | x 0.0–100.0% y 6.6–92.0% |
| `#713598` | 113, 53, 152 | 276.8° 65.2% 59.4% | purple | 8.81% | character — main | top-center | 48.3%, 27.5% | x 0.0–100.0% y 0.0–85.8% |
| `#FADF91` | 250, 223, 145 | 44.8° 42.0% 98.0% | khaki | 7.73% | character — main | middle-center | 53.1%, 58.8% | x 0.0–100.0% y 3.3–90.6% |
| `#6E3135` | 110, 49, 53 | 356.3° 55.5% 43.0% | brown | 6.08% | character — main | bottom-center | 49.4%, 70.0% | x 0.0–100.0% y 0.0–100.0% |
| `#F9BA3E` | 249, 186, 62 | 39.8° 75.3% 97.6% | coral | 5.46% | character — main | bottom-center | 56.8%, 67.0% | x 2.7–100.0% y 17.9–89.2% |
| `#F9EBF7` | 249, 235, 247 | 307.7° 5.3% 97.5% | lavender | 4.23% | character — main | bottom-center | 48.7%, 69.4% | x 0.0–100.0% y 0.0–90.6% |
| `#BD9DA1` | 189, 157, 161 | 352.5° 17.0% 74.1% | tan | 3.48% | character — main | middle-center | 50.5%, 56.4% | x 0.0–100.0% y 3.8–91.0% |
| `#EE3BE8` | 238, 59, 232 | 302.0° 75.2% 93.2% | magenta | 3.22% | character — main | middle-center | 48.3%, 62.2% | x 0.0–100.0% y 0.0–86.3% |
| `#1787C3` | 23, 135, 195 | 200.9° 88.4% 76.5% | royal blue | 2.12% | accent / effects | middle-center | 52.9%, 50.6% | x 30.9–74.5% y 12.7–74.5% |

Background key(s): `#160B0D` (18.16%, background)

### v2_yuno.png — Black Clover / Yuno

Distinct colors (≥0.1%): **241** · raw unique: 175,636

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#0F0B0A` | 15, 11, 10 | 13.2° 31.2% 5.9% | black | 16.92% | character — main | bottom-center | 57.4%, 77.9% | x 0.0–100.0% y 20.8–100.0% |
| `#FDFCED` | 253, 252, 237 | 56.7° 6.3% 99.2% | white | 12.33% | character — main | middle-center | 49.8%, 55.4% | x 0.0–100.0% y 0.9–100.0% |
| `#B38E69` | 179, 142, 105 | 29.3° 41.2% 70.4% | gray | 11.7% | character — main | middle-center | 46.3%, 37.2% | x 0.0–100.0% y 1.9–100.0% |
| `#F6E6BC` | 246, 230, 188 | 43.6° 23.4% 96.4% | peach | 10.61% | character — main | middle-center | 45.6%, 48.8% | x 0.0–100.0% y 0.5–100.0% |
| `#7A9DE8` | 122, 157, 232 | 220.9° 47.7% 91.1% | sky blue | 9.59% | background — scene (busy) | top-center | 53.1%, 5.8% | x 0.0–100.0% y 0.0–17.5% |
| `#D4B28F` | 212, 178, 143 | 30.5° 32.7% 83.2% | tan | 8.51% | character — main | middle-center | 47.4%, 42.5% | x 0.0–100.0% y 7.5–100.0% |
| `#765B1E` | 118, 91, 30 | 41.4° 74.2% 46.2% | olive | 7.52% | character — main | bottom-center | 51.6%, 73.7% | x 0.0–99.3% y 9.4–100.0% |
| `#CBBDD0` | 203, 189, 208 | 283.3° 9.4% 81.6% | silver | 6.14% | character — main | top-center | 52.0%, 24.4% | x 0.0–100.0% y 0.0–98.1% |
| `#E9E176` | 233, 225, 118 | 55.8° 49.2% 91.2% | khaki | 5.99% | character — main | middle-center | 39.9%, 64.6% | x 0.0–100.0% y 12.7–100.0% |
| `#84714E` | 132, 113, 78 | 38.5° 41.0% 51.8% | gray | 5.65% | character — main | middle-center | 51.0%, 46.6% | x 0.0–100.0% y 0.9–100.0% |
| `#B4A234` | 180, 162, 52 | 51.7° 70.8% 70.5% | olive | 2.88% | accent / effects | bottom-center | 45.5%, 74.0% | x 0.7–100.0% y 30.7–100.0% |
| `#908B94` | 144, 139, 148 | 271.4° 5.8% 58.0% | gray | 2.16% | character — detail / shading | top-center | 50.9%, 28.0% | x 0.0–100.0% y 0.0–99.5% |

Background key(s): `#7A9DE8` (9.59%, background — scene (busy))

### v2_yusuke.png — Yu Yu Hakusho / Yusuke Urameshi

Distinct colors (≥0.1%): **236** · raw unique: 180,969

| Key | RGB | HSV | Name | Coverage | Role | Region | Centroid | Bbox |
|-----|-----|-----|------|----------|------|--------|----------|------|
| `#030403` | 3, 4, 3 | 166.6° 24.2% 1.4% | black | 24.12% | character — main | middle-center | 50.0%, 66.5% | x 0.0–100.0% y 17.0–100.0% |
| `#1B2151` | 27, 33, 81 | 233.5° 66.8% 31.6% | midnight blue | 12.33% | background | top-center | 47.2%, 29.7% | x 0.0–100.0% y 0.0–100.0% |
| `#333A6F` | 51, 58, 111 | 232.8° 54.1% 43.7% | midnight blue | 10.52% | character — main | middle-center | 51.3%, 41.1% | x 0.0–100.0% y 0.0–100.0% |
| `#604188` | 96, 65, 136 | 266.3° 51.9% 53.2% | indigo | 8.82% | character — main | top-center | 51.1%, 29.1% | x 0.0–100.0% y 0.0–100.0% |
| `#F28166` | 242, 129, 102 | 11.9° 58.0% 94.8% | salmon | 8.13% | character — main | middle-center | 47.4%, 58.2% | x 0.0–100.0% y 12.3–97.2% |
| `#CC5878` | 204, 88, 120 | 343.7° 56.7% 79.9% | salmon | 7.89% | character — main | middle-center | 51.5%, 46.7% | x 0.0–100.0% y 10.8–97.6% |
| `#9C578F` | 156, 87, 143 | 311.4° 44.4% 61.1% | gray | 7.51% | character — main | middle-center | 57.2%, 40.6% | x 0.0–100.0% y 0.0–98.6% |
| `#F3BA7C` | 243, 186, 124 | 31.4° 49.1% 95.4% | tan | 7.49% | character — main | middle-center | 50.2%, 63.6% | x 0.0–100.0% y 23.1–97.2% |
| `#6E3A39` | 110, 58, 57 | 1.0° 48.0% 43.0% | brown | 3.79% | character — main | bottom-center | 46.1%, 67.7% | x 0.0–100.0% y 0.0–97.6% |
| `#51ECEB` | 81, 236, 235 | 179.8° 65.4% 92.4% | turquoise | 3.58% | character — main | middle-center | 45.9%, 44.9% | x 6.7–80.5% y 3.8–100.0% |
| `#ECF6E7` | 236, 246, 231 | 98.1° 6.2% 96.5% | beige | 3.14% | character — main | middle-center | 49.3%, 50.1% | x 18.1–96.6% y 4.2–95.8% |
| `#449DA2` | 68, 157, 162 | 183.1° 58.0% 63.6% | gray | 2.69% | accent / effects | middle-center | 48.2%, 53.0% | x 6.7–80.5% y 3.3–100.0% |

Background key(s): `#1B2151` (12.33%, background)

## 4. How to use the keys (the owner's workflow)

1. Point at a color in any poster and ask what key it is — find the poster in §3,
   match the region/role, read the hex.
2. To change a color: name the old key and the new key (e.g. "the Sailor Moon
   background `#FA00A7` → diary pink `#FD62A3`"). The change happens on the
   background layer only — see §5 — so the character, lines and effects are
   untouched.
3. For lighting and atmosphere: the master palette (§2) is the universe's color
   language. Light a scene with the top pinks + near-blacks; push a character
   with one saturated accent from their poster's palette.
4. New posters and art ship with their keys: run the extractor on the new file and
   append its table here. The library grows with the universe.

## 5. Layer standard + the proven swap

Real production style: every piece ships as SEPARATE layers, saved, so any color
can be changed by key without ruining the scene. For these finished AI posters
the separation is extracted, not drawn — the layers live in `layers/` next to
this library:

- **Line work** — `layers/<file>-lines.png`: black line art on white (and a
  transparent variant `-lines-alpha.png`). Extracted with OpenCV: bilateral
  filter → Canny edge detection (thresholds from the image median, sigma 0.33) →
  morphological close. Real line-art extraction, researched — not hand-traced.
  Honest limit: AI posters have no true vector line layer, so the extracted lines
  are an edge map — clean for cel-style posters, noisier where the AI used soft
  shading. The lines are a working layer, not a redraw.
- **Flat color** — `layers/<file>-flat.png`: the poster recolored to its own 12
  palette colors (nearest cluster center per pixel). This is the recolorable
  layer: change a palette entry here and the whole flat area follows.
- **Background** — `layers/<file>-bg.png`: background-cluster pixels isolated,
  everything else transparent. The layer a background-key swap touches.
- **Character / rest** — `layers/<file>-char.png`: everything that is not the
  background cluster, on transparency.

**The swap, proven:** `layers/swap-sailor-moon/` — the Sailor Moon background
key `#FA00A7` swapped to diary pink `#FD62A3` (the Dream Girl logo pink, from
`v2_logo-v2.png`). Before/after in `swap-sailor-moon-before-after.jpg`. The
scene does not break: Sailor Moon, the moon, the wand, the stars and the line work
are untouched — only the background key changed, because the swap runs on the
background layer by key match (pixels within ΔE tolerance of the key), never by
painting over the picture.

**Standing rule going forward:** every future poster and art piece ships as
line / flat color / shading / effects / background as separate files. The owner
can point at any color, ask its key, name a new key, and the change lands on
that layer only.

## 6. Tool record

- Extraction: `work/extract_colors.py` (numpy KMeans, seed 42, K=12) + Pillow
  MEDIANCUT quantize. Re-runnable on any new poster.
- Swatches: `work/make_swatches.py` (Pillow).
- Layers: `work/extract_layers.py` (OpenCV Canny + palette mapping).
- Machine-readable: `work/color-keys.json` (poster → colors with hex / rgb /
  hsv / hsl / name / coverage / role / region / centroid / bbox).
- Sources: the 34 PNGs in `production/backgrounds/textures/posters-v2/` (AI Poster
  Pack V1, branch `posters/ai-pack-v1`).
