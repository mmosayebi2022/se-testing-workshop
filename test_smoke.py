from playwright.sync_api import sync_playwright

def test_login_page_opens():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path="/snap/bin/chromium",
            headless=False,
        )
        page = browser.new_page()
        page.goto("https://www.saucedemo.com")
        assert "Swag Labs" in page.title()
        browser.close()
