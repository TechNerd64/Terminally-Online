# Library Imports
from playwright.sync_api import sync_playwright
from prompt_toolkit import prompt
from rich.console import Console

# Local Imports
from assets.capture import capture_website, launch_browser_process, close_browser_process
from assets.completer import DomainCompleter


print("Starting Test...")

## Test the capture_website function
def main():
    console = Console()
    playwright, browser, context, page = launch_browser_process()
    
    url = prompt("Enter Website: ", completer=DomainCompleter(), complete_while_typing=True)
    url = url.strip()
    if not url.startswith(("https://", "http://")):
        url = "https://" + url

    try:
        while True:
            try:
                print("Opening URL:", url)
                capture = capture_website(url, page)
                console.print(capture, end="\n")
            except Exception as e:
                print(f"An Error Occured: {e}")
    except KeyboardInterrupt:
        print("\n Closing \x1B[3Terminally Online\x1B[0m...")

    finally:
         close_browser_process(playwright, browser, context)




if __name__ == "__main__":
    main()