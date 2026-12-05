# Library Imports
from playwright.sync_api import sync_playwright
from prompt_toolkit import prompt

# Local Imports
from capture import capture_website
from completer import DomainCompleter

print("Starting Test...")

## Test the capture_website function
def main():
    
    url = prompt("Enter Website: ", completer=DomainCompleter(), complete_while_typing=True)

    capture = capture_website(url)
    print("Opening URL:", url)
    print(capture)




if __name__ == "__main__":
    main()