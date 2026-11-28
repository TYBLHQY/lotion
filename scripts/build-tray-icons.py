"""Build Electron's light and dark Linux tray images from the official ICO."""

import sys
from pathlib import Path

from PIL import Image, ImageOps


source, destination = map(Path, sys.argv[1:])
with Image.open(source) as icon:
    size = (64, 64)
    if size in icon.ico.sizes():
        normal = icon.ico.getimage(size).convert("RGBA")
    else:
        # Pillow opens the largest ICO frame when no size is specified.
        normal = icon.convert("RGBA")
        normal.thumbnail(size)

normal.save(destination / "linuxTrayIcon.png")
inverted = ImageOps.invert(normal.convert("RGB"))
inverted.putalpha(normal.getchannel("A"))
inverted.save(destination / "linuxTrayIconInverted.png")
