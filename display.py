# Library Imports
import asyncio
from prompt_toolkit import PromptSession
from rich.console import Console
import sys

# Local Imports
from assets.capture import capture_website, launch_browser_process, close_browser_process
from assets.completer import DomainCompleter


print("Starting Test...")
console = Console()

## Test the capture_website function
async def main():
    playwright = None
    browser = None
    context = None
    session = PromptSession(completer=DomainCompleter(), complete_while_typing=True, reserve_space_for_menu=0)
    
    console.clear()

    try:
        playwright, browser, context, page = await launch_browser_process()
        while True:
            url = await session.prompt_async("Enter Website: ")
            url = url.strip()
            if not url:
                continue
            if not url.startswith(("https://", "http://")):
                url = "https://" + url

            try: 
                print("Opening URL:", url)
                capture = await capture_website(url, page)
                await hard_clear()
                if capture != "no change":
                    console.print(capture, end="\n")
            except Exception as e:
                print(f"An Error Occured: {e}")
    finally:
        if playwright is not None:
            await close_browser_process(playwright, browser, context)

async def hard_clear():
    console.clear()
    sys.stdout.write("\033[3J")
    sys.stdout.flush()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nClosing Terminally Online...")