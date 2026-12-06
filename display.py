# Library Imports
import asyncio
from prompt_toolkit import PromptSession
from prompt_toolkit.application import run_in_terminal
from rich.console import Console
import sys

# Local Imports
from assets.capture import capture_website, launch_browser_process, close_browser_process
from assets.completer import DomainCompleter

refresh_rate = 5
sleep_rate = 1 / refresh_rate 

print("Starting Test...")
console = Console()
current_url = "https://example.com"
url_changed = asyncio.Event()
render_task = None
refresh_rate = 5
sleep_rate = 60 / refresh_rate 
print(sleep_rate)

## Test the capture_website function
async def main():
    global current_url
    playwright = None
    browser = None
    context = None
    session = PromptSession(completer=DomainCompleter(), complete_while_typing=True, reserve_space_for_menu=0)
    
    console.clear()

    try:
        playwright, browser, context, page = await launch_browser_process()
        render_task = asyncio.create_task(render_loop(page))

        while True:
            url = await session.prompt_async("Enter Website: ")
            url = url.strip()
            if not url:
                continue
            if not url.startswith(("https://", "http://")):
                url = "https://" + url

            current_url = url

    finally:
        if render_task is not None:
            render_task.cancel()
            await asyncio.gather(render_task, return_exceptions=True)
        if playwright is not None:
            await close_browser_process(playwright, browser, context)
            

# Render Loop for "live" viewing

async def render_loop(page):
    global current_url, sleep_rate

    while True:
        try:
            capture = await capture_website(current_url, page)

            if capture != "no change":
                def display():
                    # Update terminal screen
                    console.clear()
                    console.print(capture)

                await run_in_terminal(display)

        except Exception as e:
            await run_in_terminal(
                lambda: console.print(f"[red]Rendering error: {e}[/red]")
            )

        await asyncio.sleep(sleep_rate)


async def hard_clear():
    sys.stdout.write("\033[2J\033[H\033[3J")
    sys.stdout.flush()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nClosing Terminally Online...")