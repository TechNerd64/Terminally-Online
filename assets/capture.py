from playwright.sync_api import sync_playwright
from PIL import Image
from io import BytesIO
from assets.converter import image_to_ascii

def launch_browser_process():
    url = "https://example.com"
    playwright = sync_playwright().start()
    
    browser = playwright.chromium.launch(headless=True)
    context = browser.new_context(
        viewport={"width": 1280, "height": 720}
    )
        
    page = context.new_page()
    return playwright, browser, context, page


def capture_website(url, page):
        page.goto(url, wait_until="domcontentloaded") # Ensure page is fully loaded before taking screenshot

        screenshot = page.screenshot()
        image = Image.open(BytesIO(screenshot))
        image.load() # Make sure image is fully loaded into memory before processing
        return image_to_ascii(image)

def close_browser_process(playwright, browser, context):
       try:
        context.close()
       finally:
            try:
                browser.close()
            finally:
                playwright.stop()