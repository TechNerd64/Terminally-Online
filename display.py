
# Library Imports
import asyncio

# Local Imports
from assets.capture import (
    capture_website,
    launch_browser_process,
    close_browser_process
)
from assets.interface import TerminalInterface
from assets.completer import DomainCompleter


refresh_rate = 5
sleep_rate = 1 / refresh_rate

current_url = "https://example.com"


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

        if not url.startswith(("https://", "http://")):
            url = "https://" + url

        current_url = url
        interface.update_status(f"Loading: {url}")

    interface.on_url_submit = handle_url

    try:
        playwright, browser, context, page = (await launch_browser_process())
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

    while True:
        try:
            capture = await capture_website(
                current_url,
                page
            )
            if capture != "no change":
                interface.update_browser(capture)
            interface.update_status(f"Connected | {current_url}")
        except Exception as e:
            interface.update_status(f"Rendering error: {e}")

        await asyncio.sleep(sleep_rate)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nClosing Terminally Online...")