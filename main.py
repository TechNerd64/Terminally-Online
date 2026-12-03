from playwright.sync_api import sync_playwright, Playwright

def run(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.google.com")
    page.fill("input[name='q']", "Playwright Python")

    page.wait_for_timeout(1000)
    print("closing browser...")
    browser.close()
    print("browser closed.")

with sync_playwright() as playwright:
    run(playwright)