# checks that clicking a filter never moves the other filters
# needs: pip install playwright && playwright install chromium
# run from the assignment-4 folder: python code/check_controls.py
import pathlib
from playwright.sync_api import sync_playwright

url = pathlib.Path("app.html").resolve().as_uri()
ids = ["groupby", "freq", "status"]

def positions(page):
    out = []
    for i in ids:
        for b in page.locator(f"#{i} button").all():
            box = b.bounding_box()
            out.append((round(box["x"]), round(box["y"])))
    return out

with sync_playwright() as p:
    browser = p.chromium.launch()
    for width in (1300, 1100):
        page = browser.new_page(viewport={"width": width, "height": 900})
        page.goto(url)
        page.wait_for_timeout(300)
        before = positions(page)
        moved = 0
        for i in ids:
            for k in range(page.locator(f"#{i} button").count()):
                page.locator(f"#{i} button").nth(k).click()
                page.wait_for_timeout(100)
                if positions(page) != before:
                    moved += 1
                    print(f"width {width}: moved after clicking {i} #{k}")
                # put the filters back
                page.reload()
                page.wait_for_timeout(200)
        print(f"width {width}: {'OK, nothing moved' if moved == 0 else str(moved) + ' clicks moved something'}")
    browser.close()
