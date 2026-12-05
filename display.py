# Library Imports
from playwright.sync_api import sync_playwright
from prompt_toolkit import prompt
from rich.console import Console

# Local Imports
from assets.capture import capture_website
from assets.completer import DomainCompleter

print("Starting Test...")

## Test the capture_website function
def main():
    console = Console()
    
    url = prompt("Enter Website: ", completer=DomainCompleter(), complete_while_typing=True)
    if not url.startswith(("https://", "http://")):
        url = "https://" + url

    try:
        capture = capture_website(url)
        print("Opening URL:", url)
        console.print(capture, end="\n")
    except:
        print("An Error Occured, please try again!")




if __name__ == "__main__":
    # TEMP REMOVE THIS LATER!!!  I need to allow constant refreshing of screen
    while True:
        main()