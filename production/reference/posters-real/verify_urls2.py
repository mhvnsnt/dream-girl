#!/usr/bin/env python3
"""Round 2: hash-verify source URLs for ALL 68 reference files.

Round 1 (verify_urls.py) matched 16/32 batch 1-2 files. The other 16 missed
because the searched candidates were wrong -- the ORIGINAL download URLs were
recovered from the lane's own download commands (process history), so this
round tests those originals first, plus batch 3-4 originals (never tested).
Files already verified in round 1 carry only their winning URL here.
Usage: python3 verify_urls2.py
"""
import hashlib, json, math, os, subprocess, sys
from urllib.parse import urlparse

try:
    from PIL import Image
except ImportError:
    Image = None

REFS = os.path.expanduser("~/workspace/_poster-references-real-20261114/references")
TMP = "/tmp/urlcheck2"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"

CANDIDATES = {
 # --- batch 1: dragon-ball-z / naruto / sailor-moon / yu-yu-hakusho ---
 "dragon-ball-z/jump-cover-01.jpg": [
   "https://img.mandarake.co.jp/webshopimg/01/00/962/0100017962/010001796220.jpg"],
 "dragon-ball-z/key-visual-01.jpg": [
   "https://image.tmdb.org/t/p/w342/nxZEdYcHMuD8SSuwusDnK9CD2H1.jpg",
   "https://rreelstream.live/_next/image?url=https%3A%2F%2Fimage.tmdb.org%2Ft%2Fp%2Fw342%2FnxZEdYcHMuD8SSuwusDnK9CD2H1.jpg&w=750&q=75"],
 "dragon-ball-z/movie-poster-01.jpg": [
   "https://image.tmdb.org/t/p/w1920/5oah7PlgSXNwFBYh2mMhte5Hh2S.jpg"],
 "dragon-ball-z/movie-poster-02.jpg": [
   "https://image.tmdb.org/t/p/w500/5elbm3iLgGQ6nA5vqUmi9vIojbF.jpg",
   "https://whattostream.ai/_next/image?url=https%3A%2F%2Fimage.tmdb.org%2Ft%2Fp%2Fw500%2F5elbm3iLgGQ6nA5vqUmi9vIojbF.jpg&w=1200&q=75&dpl=dpl_3Eu2F1WULzNmksDs1TLCZtKDVVaT"],
 "naruto/jump-cover-01.jpg": [
   "https://jumpichiban.com/cdn/shop/files/weekly-shonen-jump-28-2007-naruto.jpg?v=1738180926&width=800"],
 "naruto/jump-cover-02.jpg": [
   "https://naruto-official.com/special/cover_gallery/25/085_2005_17n_001_ext.webp"],
 "naruto/key-visual-01.jpg": [
   "https://otakudome.com/wp-content/uploads/2015/11/NarutoShippuden-Anime-KeyVisual-WithCopy.jpg"],
 "naruto/series-poster-01.jpg": [
   "https://image.tmdb.org/t/p/w440_and_h660_bestv2/fOZw8zggTTmG8kg1uc21UcJmJC1.jpg"],
 "sailor-moon/key-visual-01.jpg": [
   "https://pbs.twimg.com/media/EoC1nYLUwAEUdJx.jpg"],
 "sailor-moon/manga-cover-01.jpg": [
   "https://figuya-media.com/cdn-cgi/image/width=1600,quality=85,format=auto,fit=scale-down/uploads/store/b91ca91a6da9bf813f347d032405d034.png"],
 "sailor-moon/manga-cover-02.jpg": [
   "https://thecodex.wiki/images/b/bd/Kanzenban_10.jpg"],
 "sailor-moon/promo-poster-01.jpg": [
   "https://cdn-eu.anidb.net/images/main/323802.jpg"],
 "yu-yu-hakusho/jump-cover-01.jpg": [
   "https://i.pinimg.com/originals/d1/3f/01/d13f018d483239f53b3172de315d399b.jpg"],
 "yu-yu-hakusho/jump-cover-02.png": [
   "https://i.ebayimg.com/images/g/vUIAAOSw841ksI2I/s-l1600.png"],
 "yu-yu-hakusho/poster-01.jpg": [
   "https://theposterdb.com/api/assets/100471"],
 "yu-yu-hakusho/promo-poster-01.jpg": [
   "https://media.animeoshi.com/anime/images/legacy-upscaled/1395777875.jpg?w=3840"],
 # --- batch 2: jojo / mha / uzumaki / sanrio ---
 "jojos-bizarre-adventure/manga-cover-01.jpg": [
   "https://i.pinimg.com/originals/b3/ec/8f/b3ec8fe27f8f71d660abc5319cbeaa35.jpg"],
 "jojos-bizarre-adventure/manga-cover-02.jpg": [
   "https://cdn.shopify.com/s/files/1/0748/3295/products/jojos_bizarre_adventure_part01_01_rgb_hp-28ee7108-e303c3c8_1024x.jpg?v=1629388973"],
 "jojos-bizarre-adventure/key-visual-01.jpg": [
   "https://image.tmdb.org/t/p/w500/ieP7Q9z24sNUfVNFC38rYBw6yxq.jpg",
   "https://wsrv.nl/?url=https%3A%2F%2Fimage.tmdb.org%2Ft%2Fp%2Fw500%2FieP7Q9z24sNUfVNFC38rYBw6yxq.jpg&w=1024&q=75&output=webp&n=-1"],
 "jojos-bizarre-adventure/key-visual-02.jpg": [
   "https://livedoor.blogimg.jp/animemory_29/imgs/e/d/edc92173.jpg"],
 "my-hero-academia/manga-cover-01.jpg": [
   "https://comicstripstore.com/wp-content/uploads/2023/12/WhatsApp-Image-2023-12-28-at-13.57.15-1.jpeg"],
 "my-hero-academia/manga-cover-02.jpg": [
   "http://everafterbooks.myshopify.com/cdn/shop/files/9781421588667.jpg?v=1755042186&width=1024"],
 "my-hero-academia/key-visual-01.jpg": [
   "https://animeuknews.net/app/uploads/2017/12/MyHeroAcademia_S2_poster-logo-668x1024.jpeg"],
 "my-hero-academia/series-poster-01.jpg": [
   "https://image.tmdb.org/t/p/w500/i96gOBSlramMWjcFiZQmucheBc4.jpg"],
 "junji-ito-uzumaki/manga-cover-01.png": [
   "http://mangatecagt.minegocio-go.com/web/image/product.template/3784/image_1024?unique=dc7c1b7"],
 "junji-ito-uzumaki/manga-cover-02.jpg": [
   "https://www.picclickimg.com/NH4AAOSwzFhmf2BJ/Libro-de-bolsillo-comercial-2012-Uzumaki-Spiral-Into.webp"],
 "junji-ito-uzumaki/movie-poster-01.jpg": [
   "https://posterspy.com/wp-content/uploads/2021/08/uzumaki-Poster-18-x-24-web.jpg"],
 "junji-ito-uzumaki/movie-poster-02.jpg": [
   "https://i.pinimg.com/originals/cd/ff/17/cdff174e6991e07ff1dace37dac31580.jpg",
   "https://images-na.ssl-images-amazon.com/images/I/81i-bX41hXL._AC_SL3840_.jpg"],
 "sanrio-hello-kitty/poster-01.jpg": [
   "https://static.posters.cz/image/750/4744.jpg"],
 "sanrio-hello-kitty/poster-02.jpg": [
   "https://www.mudiposter.com/upload/cute-black-pattern-poster-fiyatlari-MPD261F16-1.jpg"],
 "sanrio-hello-kitty/poster-03.jpg": [
   "https://www.minoas.gr/image/cache/catalog/banners/b2c/home/top%20right/10-25/2Sanrio_horizontal-bottom_banner-1070x716px-1070x716.jpg.webp"],
 "sanrio-hello-kitty/poster-04.jpg": [
   "https://wallpaperbat.com/img/48917374-glow-in-the-dark-wall-poster.jpg"],
 # --- batch 3: tokyo-ghoul / psycho-pass / jujutsu-kaisen / hunter-x-hunter ---
 "tokyo-ghoul/manga-cover-01.png": [
   "https://i.ebayimg.com/images/g/tkoAAOSwscJnaELt/s-l1600.png"],
 "tokyo-ghoul/key-visual-01.jpg": [
   "https://artworks.thetvdb.com/banners/posters/5c81c0907c983.jpg"],
 "tokyo-ghoul/key-visual-02.jpg": [
   "https://stat.ameba.jp/user_images/20190416/10/fuwauki/95/22/j/o0312057014392090317.jpg?caw=800"],
 "tokyo-ghoul/key-visual-03.jpg": [
   "https://miraianime.net/wp-content/uploads/Tokyo-Ghoul-Re-1.jpg"],
 "psycho-pass/key-visual-01.jpg": [
   "https://image.tmdb.org/t/p/w780/8wzbrCeb0HMOQe6ndKLPcMnshfq.jpg"],
 "psycho-pass/key-visual-02.jpg": [
   "https://animehub.club/_next/image?url=https%3A%2F%2Fst.kp.yandex.net%2Fimages%2Ffilm_big%2F707090.jpg&w=640&q=60"],
 "psycho-pass/movie-poster-01.jpg": [
   "https://image.tmdb.org/t/p/original/fTSs5t0rhUfZqlHv86HeyzrTpRL.jpg"],
 "psycho-pass/movie-poster-02.jpg": [
   "https://images.theposterdb.com/prod/public/images/posters/optimized/movies/5315/n7r9ApFHALzWByU6EN5n8MtZn7kcAApvn5DNUekl.jpg"],
 "jujutsu-kaisen/manga-cover-01.jpg": [
   "https://www.animeversand.shop/thumbnail/cb/4c/7b/1680176092/MNG12803_01_1920x1920.jpg"],
 "jujutsu-kaisen/manga-cover-02.jpg": [
   "https://mangahub.store/cdn/shop/files/9781974725328_manga-jujutsu-kaisen-volume-14-primary.jpg?v=1740236076&width=360"],
 "jujutsu-kaisen/key-visual-01.jpg": [
   "https://i1.wp.com/saikoanimes.net/wp-content/uploads/2020/09/Jujutsu-Kaisen-Poster-min.jpg",
   "https://saikoanimes.net/wp-content/uploads/2020/09/Jujutsu-Kaisen-Poster-min.jpg"],
 "jujutsu-kaisen/movie-poster-01.jpg": [
   "https://animehunch.com/wp-content/uploads/2021/10/jjk0-kv-2-724x1024.jpg"],
 "hunter-x-hunter/manga-cover-01.jpg": [
   "https://www.comics.nl/wp-content/uploads/2017/06/hunter-x-hunter-1.jpg"],
 "hunter-x-hunter/manga-cover-02.jpg": [
   "https://cache2-ebookjapan.akamaized.net/contents/thumb/l/RR162560.jpg?20161121172906"],
 "hunter-x-hunter/key-visual-01.jpg": [
   "https://berryanimes.com/images/S/pv-target-images/a597f109f657ca5f50d97884bf655a967402afa635eac002b3c63ef64eb97302/poster-24.jpg"],
 "hunter-x-hunter/key-visual-02.jpg": [
   "https://berryanimes.com/images/S/pv-target-images/a597f109f657ca5f50d97884bf655a967402afa635eac002b3c63ef64eb97302/poster-25.jpg"],
 # --- batch 4: fullmetal / black-clover / bleach / inuyasha / attack-on-titan ---
 "fullmetal-alchemist/manga-cover-01.jpg": [
   "https://vinhanverkkokauppa.fi/onix/media/2265779.jpg?size=max800&cl=888051&ch=3fdc01b7bc674a8b06c42224d270e903"],
 "fullmetal-alchemist/key-visual-01.jpg": [
   "https://image.tmdb.org/t/p/w300_and_h450_bestv2/7p6ORFvpHOrrRBLt829AzA81vhH.jpg"],
 "fullmetal-alchemist/key-visual-02.jpg": [
   "http://www.yourdecoration.it/cdn/shop/files/abystyle-abydco614-fullmetal-alchemist-group-poster-38x52cm.jpg?v=1767620003"],
 "fullmetal-alchemist/movie-poster-01.jpg": [
   "https://image.tmdb.org/t/p/original/pBTMwJQp5h5si0fUsPqRLbCEm4W.jpg"],
 "black-clover/manga-cover-01.jpg": [
   "https://panaches.app/media/public_site/culture/volumes/13792/2026/09/black-clover-t1.jpg"],
 "black-clover/manga-cover-02.jpg": [
   "https://cdn.cultura.com/cdn-cgi/image/width=0/media/pim/1_metadata-image-56231825.jpeg"],
 "black-clover/key-visual-01.jpg": [
   "https://cdn.europosters.eu/image/750/julisteet/black-clover-i152417.jpg"],
 "black-clover/key-visual-02.jpg": [
   "https://cdn.27.ua/sc--media--prod/default/3b/30/04/3b3004b9-7210-41ab-b66e-e6e752e3f1fa.jpg"],
 "bleach/manga-cover-01.jpg": [
   "https://is3-ssl.mzstatic.com/image/thumb/Publication6/v4/22/b2/8b/22b28b98-7707-4d54-8f85-ac3ec02978e3/9781421547442.jpg/640x0w.jpg"],
 "bleach/manga-cover-02.jpg": [
   "https://media.versedb.com/uploads/series/bleach-2002-178227/bleach-2002-178227-1w2ckb6-cover_md.webp"],
 "bleach/key-visual-01.jpg": [
   "https://tubeculture.co/_next/image/?url=https%3A%2F%2Fassets.tube.hk%2Fimages%2Ftitles%2Ftv%2F407%2Fposters%2Fbleach_thousandyear_blood_war-s4_japan.jpg&w=1920&q=75"],
 "bleach/key-visual-02.jpg": [
   "https://i.ebayimg.com/images/g/4KAAAOSwAvBm18m0/s-l1200.jpg"],
 "inuyasha/manga-cover-01.jpg": [
   "https://exlibris.azureedge.net/covers/9783/7704/8549/9/9783770485499xxl.jpg"],
 "inuyasha/manga-cover-02.png": [
   "https://media.anobii.com/covers/02eea98ad3a1333227/300/441/1/paperback/png/1643819186"],
 "inuyasha/key-visual-01.jpg": [
   "https://p2.bahamut.com.tw/B/2KU/86/fda36f32c69114e7cf9d9917ae19lnm5.JPG"],
 "inuyasha/key-visual-02.jpg": [
   "https://artworks.thetvdb.com/banners/posters/5c58991bbfe8d.jpg"],
 "attack-on-titan/manga-cover-01.png": [
   "https://www.skjam.com/wp-content/uploads/2025/02/AOT1.png"],
 "attack-on-titan/manga-cover-02.png": [
   "https://manayga.de/cdn/shop/files/AttackonTitan12.png?v=1711192104"],
 "attack-on-titan/key-visual-01.jpg": [
   "https://image.tmdb.org/t/p/w1280/qhvHCNh4fDTB556mf2zdPxCmGbi.jpg"],
 "attack-on-titan/key-visual-02.jpg": [
   "https://berryanimes.com/images/S/pv-target-images/490368aa2506b5a6227841e315568203bfacb38b8ba0d06b7dee063126c36de8/poster-45.jpg"],
}

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def download(url, dest):
    p = urlparse(url)
    referer = f"{p.scheme}://{p.netloc}/"
    r = subprocess.run(["curl", "-sS", "-L", "--max-time", "40",
                        "-A", UA, "-e", referer, "-o", dest, url],
                       capture_output=True, text=True)
    if r.returncode != 0 or not os.path.exists(dest) or os.path.getsize(dest) == 0:
        return False, (r.stderr.strip() or "empty/failed")
    return True, ""

def rms_diff(a_path, b_path):
    if Image is None:
        return None, "no PIL"
    try:
        a = Image.open(a_path).convert("RGB")
        b = Image.open(b_path).convert("RGB")
    except Exception as e:
        return None, str(e)[:80]
    orig_b_size = b.size
    if b.size != a.size:
        b = b.resize(a.size, Image.LANCZOS)
    ap, bp = list(a.getdata()), list(b.getdata())
    n = len(ap)
    s = 0.0
    for i in range(n):
        for c in range(3):
            d = ap[i][c] - bp[i][c]
            s += d * d
    return math.sqrt(s / (n * 3)), f"{a.size[0]}x{a.size[1]} vs cand {orig_b_size}"

def main():
    os.makedirs(TMP, exist_ok=True)
    results = {}
    for idx, (rel, urls) in enumerate(CANDIDATES.items()):
        local = os.path.join(REFS, rel)
        if not os.path.exists(local):
            results[rel] = {"status": "LOCAL MISSING", "matches": []}
            print(f"{rel}: LOCAL MISSING", flush=True)
            continue
        lh = sha256(local)
        found = []
        notes = []
        for i, url in enumerate(urls):
            dest = os.path.join(TMP, f"cand-{idx}-{i}")
            ok, err = download(url, dest)
            if not ok:
                notes.append(f"DL-FAIL {url} :: {err[:100]}")
                continue
            if sha256(dest) == lh:
                found.append({"url": url, "kind": "EXACT"})
                continue
            rms, info = rms_diff(local, dest)
            if rms is not None and rms < 6.0:
                found.append({"url": url, "kind": f"CONTENT rms={rms:.2f} {info}"})
            else:
                notes.append(f"no-match {url} rms={rms} {info}")
        status = "MATCH" if found else "NO MATCH"
        results[rel] = {"status": status, "matches": found, "notes": notes}
        print(f"{rel}: {status}", flush=True)
        for m in found:
            print(f"    {m['kind']}: {m['url']}", flush=True)
        for n in notes:
            print(f"    {n}", flush=True)
    n_match = sum(1 for v in results.values() if v["status"] == "MATCH")
    print(f"\nTOTAL: {n_match}/{len(results)} matched", flush=True)
    with open(os.path.join(TMP, "results2.json"), "w") as f:
        json.dump(results, f, indent=1)
    return 0

if __name__ == "__main__":
    sys.exit(main())
