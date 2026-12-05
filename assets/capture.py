from playwright.sync_api import sync_playwright
from PIL import Image
from io import BytesIO
from assets.converter import image_to_ascii

def capture_website(url):
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        context = browser.new_context(
            viewport={"width": 1280, "height": 720}
        )

        page = context.new_page()
        page.goto(url, wait_until="domcontentloaded") # Ensure page is fully loaded before taking screenshot

        screenshot = page.screenshot()
        image = Image.open(BytesIO(screenshot))
        image.load() # Make sure image is fully loaded into memory before processing

        context.close()
        browser.close()
        return image_to_ascii(image)