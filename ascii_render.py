#!/usr/bin/env python3
"""Convert an image to ASCII art."""

import sys
from PIL import Image

CHARS = " .:-=+*#%@"


def image_to_ascii(path: str, width: int = 80, invert: bool = False) -> str:
    """Convert an image file to ASCII art.

    Args:
        path: Path to the image file
        width: Output width in characters (default 80)
        invert: Reverse character mapping for light backgrounds

    Returns:
        ASCII art as a string
    """
    # Load image as grayscale
    img = Image.open(path).convert("L")
    chars = CHARS[::-1] if invert else CHARS

    # Resize (0.5 height ratio because terminal chars are ~2x tall)
    aspect = img.height / img.width
    new_height = int(width * aspect * 0.5)
    img = img.resize((width, new_height))

    # Convert pixels to characters
    result = []
    for y in range(img.height):
        row = ""
        for x in range(img.width):
            brightness = img.getpixel((x, y))
            char_index = brightness * (len(chars) - 1) // 255
            row += chars[char_index]
        result.append(row)

    return "\n".join(result)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python ascii_render.py <image> [width] [--invert]")
        sys.exit(1)

    path = sys.argv[1]
    invert = "--invert" in sys.argv
    args = [a for a in sys.argv[2:] if a != "--invert"]
    width = int(args[0]) if args else 80
    print(image_to_ascii(path, width, invert))
