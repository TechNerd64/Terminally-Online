from PIL import Image, ImageEnhance

# Possible ASCII characters to use for the conversion, ordered from darkest to lightest
ASCII_ART = "@%#*+=-:. "

def image_to_ascii(image, width=150):
    # Greyscale the image
    image = image.convert("L")
    image = ImageEnhance.Contrast(image).enhance(2)  # Increase contrast for better ASCII representation

    # Sanity checks
    print(f"Original image size: {image.size}")
    print("Minimum Brightness", min(image.getdata()))
    print("Maximum Brightness", max(image.getdata()))


    # Resize image
    aspect_ratio = image.height / image.width
    height = max(1, int(width * aspect_ratio * 0.5))
    image = image.resize((width, height))

    # Convert pixels to ASCII
    pixels = list(image.getdata())
    characters = [ASCII_ART[int(pixel / 255) * ((len(ASCII_ART) - 1))] for pixel in pixels] 

    # Create the ASCII art string by splitting the characters into lines
    rows = ["".join(characters[i:i + width]) for i in range(0, len(characters), width)]
    return "\n".join(rows)