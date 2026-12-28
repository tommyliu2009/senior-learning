import sys, json
from playwright.sync_api import sync_playwright
url = sys.argv[1]
tag = sys.argv[2] if len(sys.argv) > 2 else "local"
res = {}
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    for name, vp in (("pc", {"width": 1366, "height": 900}), ("mobile", {"width": 390, "height": 844})):
        pg = b.new_page(viewport=vp)
        errs = []
        pg.on("console", lambda m: errs.append("console:" + m.text) if m.type == "error" else None)
        pg.on("pageerror", lambda e: errs.append("pageerror:" + str(e)))
        resp = pg.goto(url, wait_until="networkidle", timeout=60000)
        out = {"status": resp.status, "title": pg.title()}
        out["cases_total"] = pg.locator(".case").count()
        out["visible_all"] = pg.locator(".case:visible").count()
        pg.select_option("#f-county", "苗栗縣")
        out["miaoli"] = pg.locator(".case:visible").count()
        pg.select_option("#f-county", "")
        pg.select_option("#f-region", "離島")
        out["island"] = pg.locator(".case:visible").count()
        pg.select_option("#f-region", "")
        pg.select_option("#f-topic", "傳統工藝")
        out["craft"] = pg.locator(".case:visible").count()
        pg.select_option("#f-topic", "")
        pg.fill("#f-q", "花蓮")
        out["search_hualien"] = pg.locator(".case:visible").count()
        pg.fill("#f-q", "zzzzqqq")
        out["search_none"] = pg.locator(".case:visible").count()
        out["empty_shown"] = pg.locator("#empty").is_visible()
        pg.click("#f-reset")
        out["after_reset"] = pg.locator(".case:visible").count()
        pg.locator("details").first.locator("summary").click()
        out["faq_open"] = pg.locator("details").first.get_attribute("open") is not None
        out["hscroll"] = pg.evaluate("document.documentElement.scrollWidth > document.documentElement.clientWidth + 1")
        out["scrollWidth"] = pg.evaluate("document.documentElement.scrollWidth")
        out["ad"] = pg.locator(".ad").inner_text()
        out["links"] = pg.locator("a[href^='http']").count()
        out["errors"] = errs
        pg.screenshot(path=f"shot_{tag}_{name}.png", full_page=False)
        res[name] = out
    b.close()
print(json.dumps(res, ensure_ascii=False, indent=1))
