from playwright.sync_api import sync_playwright

print("Starting Playwright...")

with sync_playwright() as playwright:
    print("Launching browser...")
    browser = playwright.chromium.launch(headless=False)
    print("Browser launched!")
    context = browser.new_context(
        viewport = {"width": 1280, "height": 720}
    )

    page = context.new_page()
    page.goto("https://www.github.com/TechNerd64")
    print(f"Navigated to {page.title()}!")
    print(f"URL: {page.url}")

    page.wait_for_timeout(10000)
    print("Closing browser...")
    browser.close()
    print("Browser closed!")

print("Finished!")