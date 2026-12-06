from playwright.async_api import async_playwright
from PIL import Image, ImageChops, ImageStat
from io import BytesIO
from assets.converter import image_to_ascii
import asyncio

# Global Variables
old_ss = None


# Launches the browser process in background through a headless instance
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

# Is the main part, that wraps together multiple systems for capturing and functions
async def capture_website(requested_page_url, page):

    global old_ss
    browser_lock = asyncio.Lock()

    if page.url != requested_page_url: 
        old_ss = None
        async with browser_lock:
            await page.goto(requested_page_url, wait_until="domcontentloaded") # Ensure page is fully loaded before taking screenshot
    
    #Capture initial screenshot first
    screenshot = await page.screenshot()

    if old_ss is None or check_image_change(old_ss, screenshot):
        old_ss = screenshot
        image = Image.open(BytesIO(screenshot))
        image.load() # Make sure image is fully loaded into memory before processing
        return image_to_ascii(image)
    else:
        return "no change"

# Closes the headless browser process
async def close_browser_process(playwright, browser, context):
       try:
        await context.close()
       finally:
            try:
                await browser.close()
            finally:
                await playwright.stop()

# Checks two screenshots with Pillow for differences before processing a whole new render
def check_image_change(old, new, threshold = 1.0):
     old_img = Image.open(BytesIO(old)).convert("RGB")
     new_img = Image.open(BytesIO(new)).convert("RGB")

     difference = ImageChops.difference(old_img, new_img)
     stats = ImageStat.Stat(difference)
     score = sum(stats.mean) / len(stats.mean)
     return score > threshold