from playwrite.sync_api import sync_playwright
from PIL import Image
from io import BytesIO
from converter import image_to_ascii

def capture_website(url):
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        context = browser.new_context(
            viewport={"width": 1280, "height": 720}
        )

    page = context.new_page()
    page.goto(url, wait_until="domcontentloaded")

    screenshot = page.screenshot()
    image = Image.open(BytesIO(screenshot))

    context.close()
    browser.close()
    return image_to_ascii(image)