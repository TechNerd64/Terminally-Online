from playwright.async_api import async_playwright
from PIL import Image, ImageChops, ImageStat
from io import BytesIO
from pathlib import Path
import sys
import shutil
from assets.converter import get_ascii_size, image_to_ascii


# Global Variables
old_ss = None
last_url_request = None
current_is_image = False
old_terminal_size = None

def get_resource(relative_path):
    if getattr(sys, "frozen", False):
        base_path = Path(sys._MEIPASS) # type: ignore
    else:
        base_path = Path(__file__).resolve().parent.parent
    return base_path / relative_path 

homepage_html = get_resource("homepage.html")
error_html = get_resource("errorpage.html")
USER_DATA_DIR =  Path("browser_data").resolve()


# Launches the browser process in background through a headless instance
async def launch_browser_process():
    playwright = await async_playwright().start()

    try: 
        context = await playwright.chromium.launch_persistent_context(
            user_data_dir=USER_DATA_DIR,
            headless=False,
            ignore_default_args=["--mute-audio"],
            args=["--disable-features=Translate", "--disable-save-password-bubble", "--disable-session-crashed-bubble"],
            viewport={"width": 1024, "height": 576},
            device_scale_factor=1,
            channel="chromium"
        )

        page = context.pages[0] if context.pages else await context.new_page()
        return playwright, context, page
    except Exception:
         await playwright.stop()
         raise

# Is the main part, that wraps together multiple systems for capturing and functions
async def capture_website(requested_page_url, page):

    global old_ss, last_url_request, homepage_html, current_is_image, old_terminal_size

    if last_url_request != requested_page_url: 
        old_ss = None
        last_url_request = requested_page_url
        current_is_image = False

        try:
            if requested_page_url == "homepage":
                await page.goto(homepage_html.as_uri(), wait_until="load")
            else:
                response = await page.goto(requested_page_url, wait_until="domcontentloaded", timeout=15000)
                if response:
                    headers = await response.all_headers()
                    content_type = headers.get("content-type", "")
                    current_is_image = content_type.startswith("image/") or "youtube.com" in requested_page_url

            if not current_is_image:
                content = await page.locator("body").inner_text(timeout=5000)
                if not content.strip():
                    raise ValueError("Website is empty")


        except Exception:
            current_is_image = False
            await page.goto(error_html.as_uri(), wait_until="load")
    
    #Capture initial screenshot first
    screenshot = await page.screenshot(type="jpeg", quality=70)
    image = Image.open(BytesIO(screenshot))

    terminal = shutil.get_terminal_size()
    terminal_size = (terminal.columns, terminal.lines)
    terminal_resize =  terminal_size != old_terminal_size
    if old_ss is None or check_image_change(old_ss, image) or terminal_resize:
        old_ss = image.copy()
        old_terminal_size = terminal_size
        return image_to_ascii(image, current_is_image)
    else:
        return "no change"

# Closes the headless browser process
async def close_browser_process(playwright, context):
    try:
        await context.close()
    finally:
        await playwright.stop()

# Checks two screenshots with Pillow for differences before processing a whole new render
def check_image_change(old, new, threshold = 0.25):
     old_small = old.resize((160, 90))
     new_small = new.resize((160, 90))
     difference = ImageChops.difference(old_small, new_small)
     stats = ImageStat.Stat(difference)
     score = sum(stats.mean) / len(stats.mean)
     return score > threshold

async def handle_scroll(page, direction, amount=100):
    if direction == "up":
        await page.mouse.wheel(0, -amount)

    elif direction == "down":
        await page.mouse.wheel(0, amount)

async def handle_click(page, x, y):
    viewport_size = page.viewport_size
    if viewport_size is None:
        raise RuntimeError("Bravissimo - you broke something you moron")

    width, height = get_ascii_size(
        viewport_size["width"],
        viewport_size["height"]
    )
    if not (0 <= x < width and 0 <= y < height):
        return

    click_x = (x + 0.5) * viewport_size["width"] / width
    click_y = (y + 0.5) * viewport_size["height"] / height
    await page.mouse.click(click_x, click_y)
