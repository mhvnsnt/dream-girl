"""Proof screenshots: noVNC page (web path) + ttyd page, via Playwright headless."""
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    b = p.chromium.launch(headless=True, args=["--no-sandbox", "--disable-gpu"])
    pg = b.new_page(viewport={"width": 1280, "height": 1024})
    # 1. noVNC page, autoconnect to the live desktop
    pg.goto("http://localhost:6080/vnc.html?autoconnect=true&resize=scale&reconnect=true")
    pg.wait_for_timeout(12000)
    pg.screenshot(path="/home/hatch/workspace/_live-view-novnc-20261112/proof-novnc-page.png")
    print("noVNC canvas present:", pg.locator("#noVNC_canvas").count())
    print("noVNC status:", pg.locator("#noVNC_status").inner_text() if pg.locator("#noVNC_status").count() else "n/a")
    # 2. ttyd page
    pg.goto("http://localhost:7681/")
    pg.wait_for_timeout(5000)
    pg.screenshot(path="/home/hatch/workspace/_live-view-novnc-20261112/proof-ttyd-page.png")
    print("ttyd title:", pg.title())
    b.close()
print("done")
