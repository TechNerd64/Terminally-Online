
# Library Imports
import asyncio
import time
import urllib.parse

# Local Imports
from assets.capture import (
    capture_website,
    launch_browser_process,
    close_browser_process,
    handle_scroll,
    handle_click
)
from assets.interface import TerminalInterface


refresh_rate = 15
sleep_rate = 1 / refresh_rate
current_url = "homepage"


async def main():
    global current_url

    playwright = None
    browser = None
    context = None
    render_task = None

    interface = TerminalInterface()

    # Connect address bar submissions
    def handle_url(url):
        global current_url

        if url == "homepage":
            pass
        elif url.startswith(("https://", "http://")):
                pass
        elif "." in url and " " not in url:
            url = "https://" + url

        else:
            url = f"https://www.duckduckgo.com/html/?{urllib.parse.urlencode({"q": url})}"

        current_url = url
        interface.update_status(f"Loading: {url}")

    interface.on_url_submit = handle_url

    try:
        playwright, browser, context, page = (await launch_browser_process()) # type: ignore
        interface.on_scroll = lambda direction: asyncio.create_task(handle_scroll(page, direction)) # type: ignore
        interface.on_click = lambda x, y: asyncio.create_task(handle_click(page, x, y)) # type: ignore
        render_task = asyncio.create_task(render_loop(page, interface))
        await interface.run()

    finally:
        if render_task is not None:
            render_task.cancel()
            await asyncio.gather(render_task,return_exceptions=True)

        if playwright is not None:
            await close_browser_process(
                playwright,
                browser,
                context
            )


async def render_loop(page, interface):
    global current_url, sleep_rate
    frames = 0
    fps_start = time.perf_counter()
    actual_fps = 0

    while True:
        try:
            capture = await capture_website(
                current_url,
                page
            ) # type: ignore
            if capture != "no change":
                interface.update_browser(capture)

            frames += 1
            elapsed = time.perf_counter() - fps_start
            if elapsed >= 1.0:
                actual_fps = frames / elapsed
                frames = 0
                fps_start = time.perf_counter()

            
            interface.update_status(f"Connected | {current_url}")
            interface.update_fps(f"READY | {round(actual_fps)} FPS")
        except Exception as e:
            interface.update_status(f"Rendering error: {e}")

        await asyncio.sleep(sleep_rate)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nClosing Terminally Online...")