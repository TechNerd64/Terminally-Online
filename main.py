from playwright.sync_api import sync_playwright

print("Starting Playwright...")

with sync_playwright() as playwright:
    print("Launching browser...")

    browser = playwright.chromium.launch(headless=False)
    print("Browser launched!")

    page = browser.new_page()
    print("Page created!")

    page.goto("https://www.google.com")
    print("Website loaded!")

    page.wait_for_timeout(100)

    print("Closing browser...")
    browser.close()
    print("Browser closed!")

print("Finished!")