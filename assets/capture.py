from playwright.async_api import async_playwright
from PIL import Image
from io import BytesIO
from assets.converter import image_to_ascii

# Set starter url so reloading is more efficent
url = "https://example.com"

async def launch_browser_process():

    playwright = await async_playwright().start()

    try: 
        browser = await playwright.chromium.launch(headless=True)
        context = await browser.new_context(
            viewport={"width": 1280, "height": 720}
        )
            
        page = await context.new_page()
        return playwright, browser, context, page
    except Exception:
         await playwright.stop()
         raise

async def capture_website(requested_page_url, page):
        if url != requested_page_url: 
            await page.goto(requested_page_url, wait_until="domcontentloaded") # Ensure page is fully loaded before taking screenshot

        screenshot = await page.screenshot()
        image = Image.open(BytesIO(screenshot))
        image.load() # Make sure image is fully loaded into memory before processing
        return image_to_ascii(image)

async def close_browser_process(playwright, browser, context):
       try:
        await context.close()
       finally:
            try:
                await browser.close()
            finally:
                await playwright.stop()