from playwright.sync_api import sync_playwright
from capture import capture_website

print("Starting Test...")

## Test the capture_website function
def main():
    
    url = "https://scratch.mit.edu"
    capture = capture_website(url)
    print("URL:", url)
    print(capture)




if __name__ == "__main__":
    main()