#!/usr/bin/env python3
"""Hash-verify candidate source URLs against local reference files.

For each local file, downloads each candidate URL to /tmp/urlcheck/ and:
  - EXACT: sha256 of downloaded bytes == sha256 of local file
  - CONTENT: decoded pixels match (RMS diff < 6 after resizing candidate to
    local dimensions) -- covers webp->jpg conversions and TMDB size variants
  - NO MATCH otherwise (dimensions + RMS reported for manual review)
Usage: python3 verify_urls.py
"""
import hashlib, json, os, subprocess, sys
from urllib.parse import urlparse

try:
    from PIL import Image
except ImportError:
    Image = None

REFS = os.path.expanduser("~/workspace/_poster-references-real-20261114/references")
TMP = "/tmp/urlcheck"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"

CANDIDATES = {
 "dragon-ball-z/jump-cover-01.jpg": [
   "https://img.mandarake.co.jp/webshopimg/01/00/962/0100017962/010001796220.jpg"],
 "dragon-ball-z/key-visual-01.jpg": [
   "https://image.tmdb.org/t/p/w342/bS1gToEop89CAKYKLQxEAIBDI6U.jpg"],
 "dragon-ball-z/movie-poster-01.jpg": [
   "https://images.theposterdb.com/prod/public/images/posters/optimized/movies/2656/yOF4UMOtocgoTmTLDKctMMoaQogdKTt1qAn0zXUN.jpg",
   "https://image.tmdb.org/t/p/w600_and_h900_bestv2/uVJqC187rKxQ1sJsWlKjNfAzeTk.jpg",
   "https://image.tmdb.org/t/p/w500/1E90zvgXzB46PwzfZHwgWcQFFTG.jpg"],
 "dragon-ball-z/movie-poster-02.jpg": [
   "https://images.theposterdb.com/prod/public/images/posters/optimized/movies/2654/xKESmPrXngYvL03RGc1fIteoXu10sfOCMbRAUCmX.webp",
   "https://i.ibb.co/jk2rmsg0/6d787e21edcc7b2acdbb661236b9d5a50c7bcd54947feefc14138d7983bd0ae4.jpg",
   "https://image.tmdb.org/t/p/w300/5elbm3iLgGQ6nA5vqUmi9vIojbF.jpg"],
 "naruto/jump-cover-01.jpg": [
   "https://img.mandarake.co.jp/webshopimg/01/00/052/0100399052/01003990520.jpg",
   "https://static.mercdn.net/item/detail/orig/photos/m19188475332_1.jpg",
   "https://auctions.c.yimg.jp/images.auctions.yahoo.co.jp/image/dr000/auc0205/user/cd34fe6bf598294c88f3e7cc83e78f855a7c498c264e1cefd3764a6367e7c38d/i-img1200x900-17785790366336pjl4mv107057.jpg"],
 "naruto/jump-cover-02.jpg": [
   "https://naruto-official.com/special/cover_gallery/25/085_2005_17n_001_ext.webp",
   "https://auctions.c.yimg.jp/images.auctions.yahoo.co.jp/image/dr000/auc0205/users/c5fd19f3bd44f6c70d0fa5673f6a420315d98769/i-img1200x1200-1778567968487jvl0l9.jpg"],
 "naruto/key-visual-01.jpg": [
   "https://otakudome.com/wp-content/uploads/2015/11/NarutoShippuden-Anime-KeyVisual-WithCopy.jpg"],
 "naruto/series-poster-01.jpg": [
   "https://image.tmdb.org/t/p/w500/gTjJ4SndS2T9VKrvnRQVsjtZBbS.jpg",
   "https://image.tmdb.org/t/p/w500/czaIg6qaD8oe5hkZHvUVhvJLoc0.jpg",
   "https://image.tmdb.org/t/p/w1280/gPsJ3tClM944tYIKSpn4z8PiKJm.jpg",
   "https://static0.gamerantimages.com/wordpress/wp-content/uploads/sharedimages/2024/04/naruto-shippuden-tv-series-poster.jpg?q=49&fit=contain&w=480&h=480&dpr=2"],
 "sailor-moon/key-visual-01.jpg": [
   "https://pbs.twimg.com/media/EoC1nYLUwAEUdJx.jpg"],
 "sailor-moon/manga-cover-01.jpg": [
   "https://figuya-media.com/cdn-cgi/image/width=600,quality=85,format=auto,fit=scale-down/uploads/store/08daa9ece729c2001f113038e964a3de"],
 "sailor-moon/manga-cover-02.jpg": [
   "https://thecodex.wiki/images/b/bd/Kanzenban_10.jpg",
   "https://pbs.twimg.com/media/Frbf6UGWAAIraSV.jpg:small",
   "https://cdnx.jumpseller.com/canto-da-sakura/image/75081702/resize/610/610?1774368229"],
 "sailor-moon/promo-poster-01.jpg": [
   "https://japanposter.co.uk/cdn/shop/products/20201120SailorMoon1.jpg",
   "https://image.tmdb.org/t/p/original/j4oDtNs2TfawoumPEiLm8A4HfqD.jpg",
   "https://artworks.thetvdb.com/banners/v4/movie/31904/posters/63eb901fc1410.jpg",
   "https://i.ebayimg.com/00/s/MTIwMFgxMjAw/z/WLUAAOSw2C1judWA/$_57.JPG?set_id=880000500F"],
 "yu-yu-hakusho/jump-cover-01.jpg": [
   "https://assets.mercari-shops-static.com/-/large/plain/2JLphJpdobNakWsJs5DKWJ.jpg@jpg"],
 "yu-yu-hakusho/jump-cover-02.png": [
   "https://i.ebayimg.com/00/s/MTYwMFgxMDcw/z/vUIAAOSw841ksI2I/$_1.JPG",
   "https://cdn.ome.lt/Hr75DTY6woTlagkZTSBsh3aa5yo=/fit-in/837x500/smart/filters:format(webp)/uploads/conteudo/fotos/yu-yu-hakusho-manga.jpg",
   "https://static.mercdn.net/item/detail/orig/photos/m29045233723_1.jpg?1674515900"],
 "yu-yu-hakusho/poster-01.jpg": [
   "https://theposterdb.com/api/assets/100471"],
 "yu-yu-hakusho/promo-poster-01.jpg": [
   "https://media.animeoshi.com/anime/images/legacy-upscaled/1395777875.jpg?w=3840",
   "https://images.theposterdb.com/prod/public/images/posters/optimized/shows/4215/season_c/8Y1WcaRkLYiWf0pJoVszE13YN8ZFKpW2iLvyf4qm.webp"],
 "jojos-bizarre-adventure/manga-cover-01.jpg": [
   "https://i.pinimg.com/originals/b3/ec/8f/b3ec8fe27f8f71d660abc5319cbeaa35.jpg",
   "https://i1.whakoom.com/large/32/0f/45cf155ff5514f64b95936411f935033.jpg"],
 "jojos-bizarre-adventure/manga-cover-02.jpg": [
   "https://kuroneko.lt/wp-content/uploads/2025/02/9781421578798.jpg",
   "https://bbpcdn.pstatic.gr/P/bpimg26/eMKnM/1WZcPI_SX600/2162317500/jojos-bizarre-adventure-part-1-phantom-blood-vol-1.jpg",
   "https://www.ralphiesfunhouse.com/cdn/shop/files/jojos-bizarre-adventure-vol-1-part-1-phantom-blood-hardcover-375061_1200x1200.jpg"],
 "jojos-bizarre-adventure/key-visual-01.jpg": [
   "https://wsrv.nl/?url=https%3A%2F%2Fimage.tmdb.org%2Ft%2Fp%2Fw500%2FieP7Q9z24sNUfVNFC38rYBw6yxq.jpg&w=1024&q=75&output=webp&n=-1",
   "https://image.tmdb.org/t/p/w500/ieP7Q9z24sNUfVNFC38rYBw6yxq.jpg"],
 "jojos-bizarre-adventure/key-visual-02.jpg": [
   "https://pbs.twimg.com/media/G1He9apa4AA39Yj.jpg",
   "https://wallpapercave.com/dwp2x/wp7608801.jpg",
   "https://phimmoi888.com/_ipx/q_72&s_440x660/https://storage.phimmoi888.com/movies/thumbs/a11ddd50ccea88ee0d9afeebb8cf6fd2.jpg"],
 "my-hero-academia/manga-cover-01.jpg": [
   "https://comicstripstore.com/wp-content/uploads/2023/12/WhatsApp-Image-2023-12-28-at-13.57.15-1.jpeg",
   "https://cdn.shopify.com/s/files/1/1366/3281/products/MyHeroAcademiaVolume2MangaBookFrontCover_9d60c481-0f70-4860-82f8-9d0bee46b34f.jpg?v=1647281178"],
 "my-hero-academia/manga-cover-02.jpg": [
   "http://everafterbooks.myshopify.com/cdn/shop/files/9781421588667.jpg?v=1755042186&width=1024",
   "https://libros.antoniocm.com/cover/2431/og?c=1736296628",
   "https://shop.nbdbiblion.nl/uploads/mom/VZE-2023024890.jpg"],
 "my-hero-academia/key-visual-01.jpg": [
   "https://animeuknews.net/app/uploads/2017/12/MyHeroAcademia_S2_poster-logo-668x1024.jpeg"],
 "my-hero-academia/series-poster-01.jpg": [
   "https://image.tmdb.org/t/p/w500/jnmThQ3CnTijcKvcSiwwscKacWV.jpg",
   "https://image.tmdb.org/t/p/w500/1MBghufuqgZQZZPT2iZq16LfC6U.jpg",
   "https://image.tmdb.org/t/p/w500/s1QfCkGQ6pPwPDqxOLOShvUebOK.jpg",
   "https://image.tmdb.org/t/p/w300_and_h450_bestv2/jWQC0o09mRW6dM0WB0uP0HYbaQA.jpg"],
 "junji-ito-uzumaki/manga-cover-01.png": [
   "http://mangatecagt.minegocio-go.com/web/image/product.template/3784/image_1024?unique=dc7c1b7",
   "https://www.gamecool.mx/wp-content/uploads/2024/03/42.jpg",
   "https://m.media-amazon.com/images/I/51RsucZ9RuL.jpg"],
 "junji-ito-uzumaki/manga-cover-02.jpg": [
   "https://i.ebayimg.com/images/g/kYYAAOSwE1Jlrvmq/s-l1600.jpg",
   "https://www.picclickimg.com/9U8AAOSwMctmzYI7/Uzumaki-by-Junji-Ito-Viz-English-Manga-Single.webp"],
 "junji-ito-uzumaki/movie-poster-01.jpg": [
   "https://posterspy.com/wp-content/uploads/2021/08/uzumaki-Poster-18-x-24-web.jpg"],
 "junji-ito-uzumaki/movie-poster-02.jpg": [
   "https://images-na.ssl-images-amazon.com/images/I/81i-bX41hXL._AC_SL3840_.jpg",
   "https://image.tmdb.org/t/p/w500/dS5ZG1qgjCIZWO1OvJOhbG46PaL.jpg",
   "https://tubeculture.co/_next/image/?url=https%3A%2F%2Fassets.tube.hk%2Fimages%2Ftitles%2Fmovie%2F19447%2Fposters%2Fuzumaki-japan.jpg&w=1080&q=75"],
 "sanrio-hello-kitty/poster-01.jpg": [
   "https://static.posters.cz/image/750/4744.jpg"],
 "sanrio-hello-kitty/poster-02.jpg": [
   "https://www.mudiposter.com/upload/cute-black-pattern-poster-fiyatlari-MPD261F16-1.jpg",
   "https://www.mudiposter.com/upload/cute-black-pattern-poster-fiyatlari-MPD261F16-3.jpg"],
 "sanrio-hello-kitty/poster-03.jpg": [
   "https://www.minoas.gr/image/cache/catalog/banners/b2c/home/top%20right/10-25/2Sanrio_horizontal-bottom_banner-1070x716px-1070x716.jpg.webp"],
 "sanrio-hello-kitty/poster-04.jpg": [
   "https://wallpaperbat.com/img/48917374-glow-in-the-dark-wall-poster.jpg"],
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
    """RMS pixel diff after resizing candidate to local dims. None if undecodable."""
    if Image is None:
        return None, "no PIL"
    try:
        a = Image.open(a_path).convert("RGB")
        b = Image.open(b_path).convert("RGB")
    except Exception as e:
        return None, str(e)[:80]
    if b.size != a.size:
        b = b.resize(a.size, Image.LANCZOS)
    import math
    ap, bp = list(a.getdata()), list(b.getdata())
    n = len(ap)
    s = 0.0
    for i in range(n):
        for c in range(3):
            d = ap[i][c] - bp[i][c]
            s += d * d
    return math.sqrt(s / (n * 3)), f"{a.size[0]}x{a.size[1]} vs cand {Image.open(b_path).size}"

def main():
    os.makedirs(TMP, exist_ok=True)
    results = {}
    for rel, urls in CANDIDATES.items():
        local = os.path.join(REFS, rel)
        if not os.path.exists(local):
            results[rel] = {"status": "LOCAL MISSING", "matches": []}
            print(f"{rel}: LOCAL MISSING")
            continue
        lh = sha256(local)
        found = []
        notes = []
        for i, url in enumerate(urls):
            dest = os.path.join(TMP, f"cand-{len(results)}-{i}")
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
        print(f"{rel}: {status}")
        for m in found:
            print(f"    {m['kind']}: {m['url']}")
        for n in notes:
            print(f"    {n}")
    n_match = sum(1 for v in results.values() if v["status"] == "MATCH")
    print(f"\nTOTAL: {n_match}/{len(results)} matched")
    with open(os.path.join(TMP, "results.json"), "w") as f:
        json.dump(results, f, indent=1)
    return 0

if __name__ == "__main__":
    sys.exit(main())
