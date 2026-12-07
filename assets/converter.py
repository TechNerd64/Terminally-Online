from PIL import Image, ImageEnhance
from prompt_toolkit.formatted_text import FormattedText
import shutil
import numpy as np

# Possible ASCII characters to use for the conversion, ordered from darkest to lightest
ASCII_ART = "@%#*+=-:. "
ASCII_CHARS = np.array(list(ASCII_ART))

def image_to_ascii(image):
    # Prepare the image for processing
    image = image.convert("RGB")
    image = ImageEnhance.Contrast(image).enhance(1.5)  # Increase contrast for better ASCII representation

    # Resize image
    width = shutil.get_terminal_size().columns - 50
    aspect_ratio = image.height / image.width
    height = max(1, int(width * aspect_ratio * 0.5))
    image = image.resize((width, height), Image.Resampling.BILINEAR)

    # Convert pixels to ASCII
    pixels = np.asarray(image, dtype=np.uint8)
    brightness = (
        0.299 * pixels[:, :, 0] +
        0.587 * pixels[:, :, 1] +
        0.114 * pixels[:, :, 2]
    )
    indices = (
        brightness * (len(ASCII_ART) - 1) / 255
    ).astype(np.uint8)
    ascii_pixels = ASCII_CHARS[indices]

    output = []

    for y in range(height):
        current_style = None
        current_text = []

        for x in range(width):
            r, g, b = pixels[y, x]

            style = f"fg:#{r:02x}{g:02x}{b:02x}"
            char = str(ascii_pixels[y, x])

            if style != current_style:
                if current_text:
                    output.append((current_style, "".join(current_text)))

                current_style = style
                current_text = [char]

            else:
                current_text.append(char)

        if current_text:
            output.append((current_style, "".join(current_text)))

        if y < height - 1:
            output.append(("", "\n"))

    return FormattedText(output)