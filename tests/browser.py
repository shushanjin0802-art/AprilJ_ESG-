"""Optional smoke test using Playwright and a local chromium executable."""
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
from playwright.sync_api import sync_playwright

server = ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory="docs"))
Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path="/usr/bin/chromium")
    for width in [375,768,1440]:
        p = browser.new_page(viewport={"width":width,"height":920})
        errors = []
        p.on("pageerror", lambda e: errors.append(str(e)))
        p.goto(f"http://127.0.0.1:{server.server_port}")
        p.wait_for_selector(".hero")
        p.screenshot(path=f"/tmp/home{width}.png")
        p.locator(".button").click()
        p.wait_for_selector("select")
        p.locator(".back").click()
        p.wait_for_selector(".card")
        for i in range(6):
            p.locator(".card").nth(i).click()
            p.wait_for_selector("#result", timeout=3000)
            assert p.inner_text("#result")
            for select in p.locator("select").all():
                for j in range(select.locator("option").count()):
                    select.select_option(index=j)
                    assert p.inner_text("#result") and "NaN" not in p.inner_text("#result")
            for slider in p.locator("input").all():
                slider.press("ArrowRight")
                assert slider.input_value()==slider.evaluate("e=>e.previousElementSibling.value")
            assert p.evaluate("document.documentElement.scrollWidth <= innerWidth")
            with p.expect_download() as download:
                p.locator("[download]").click()
            assert download.value.failure() is None
            p.locator(".back").click()
            p.wait_for_selector(".card")
        for link in p.locator("nav a, .brand").all():
            link.click()
            p.wait_for_timeout(100)
            assert p.evaluate("document.documentElement.scrollWidth <= innerWidth")
        assert not errors,errors
        print(width, "OK")
    browser.close()
server.shutdown()
