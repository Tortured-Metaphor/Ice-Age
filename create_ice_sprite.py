#!/usr/bin/env python3
from PIL import Image

# Create a 48x40 pixel ice formation sprite (8-bit style)
width, height = 48, 40
img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
pixels = img.load()

# Define colors (8-bit palette style)
ICE_DARK = (150, 200, 230, 255)    # Dark blue ice
ICE = (180, 220, 240, 255)          # Medium ice
ICE_LIGHT = (200, 235, 250, 255)    # Light ice
ICE_HIGHLIGHT = (230, 245, 255, 255) # Bright highlight
BLACK = (0, 0, 0, 255)

# Ice spike/stalagmite formation
pixels_to_draw = [
    # Top spike
    (24, 4, BLACK), (23, 4, BLACK), (25, 4, BLACK),
    (23, 5, BLACK), (24, 5, ICE_HIGHLIGHT), (25, 5, BLACK),
    (22, 6, BLACK), (23, 6, ICE_LIGHT), (24, 6, ICE_HIGHLIGHT), (25, 6, ICE_LIGHT), (26, 6, BLACK),
    (22, 7, BLACK), (23, 7, ICE_LIGHT), (24, 7, ICE_HIGHLIGHT), (25, 7, ICE), (26, 7, BLACK),
    (21, 8, BLACK), (22, 8, ICE), (23, 8, ICE_LIGHT), (24, 8, ICE_LIGHT), (25, 8, ICE), (26, 8, ICE), (27, 8, BLACK),

    # Upper section
    (20, 9, BLACK), (21, 9, ICE), (22, 9, ICE_LIGHT), (23, 9, ICE_HIGHLIGHT), (24, 9, ICE_LIGHT), (25, 9, ICE), (26, 9, ICE), (27, 9, BLACK),
    (19, 10, BLACK), (20, 10, ICE_DARK), (21, 10, ICE), (22, 10, ICE_LIGHT), (23, 10, ICE_HIGHLIGHT), (24, 10, ICE_LIGHT), (25, 10, ICE), (26, 10, ICE), (27, 10, ICE_DARK), (28, 10, BLACK),
    (18, 11, BLACK), (19, 11, ICE_DARK), (20, 11, ICE), (21, 11, ICE_LIGHT), (22, 11, ICE_LIGHT), (23, 11, ICE_LIGHT), (24, 11, ICE), (25, 11, ICE), (26, 11, ICE_DARK), (27, 11, ICE_DARK), (28, 11, BLACK),
    (17, 12, BLACK), (18, 12, ICE_DARK), (19, 12, ICE), (20, 12, ICE_LIGHT), (21, 12, ICE_LIGHT), (22, 12, ICE_LIGHT), (23, 12, ICE), (24, 12, ICE), (25, 12, ICE_DARK), (26, 12, ICE_DARK), (27, 12, ICE_DARK), (28, 12, BLACK),

    # Middle section (wider)
    (16, 13, BLACK), (17, 13, ICE_DARK), (18, 13, ICE), (19, 13, ICE_LIGHT), (20, 13, ICE_LIGHT), (21, 13, ICE_LIGHT), (22, 13, ICE), (23, 13, ICE), (24, 13, ICE_DARK), (25, 13, ICE_DARK), (26, 13, ICE_DARK), (27, 13, ICE_DARK), (28, 13, BLACK),
    (15, 14, BLACK), (16, 14, ICE_DARK), (17, 14, ICE), (18, 14, ICE_LIGHT), (19, 14, ICE_HIGHLIGHT), (20, 14, ICE_LIGHT), (21, 14, ICE), (22, 14, ICE), (23, 14, ICE_DARK), (24, 14, ICE_DARK), (25, 14, ICE_DARK), (26, 14, ICE_DARK), (27, 14, ICE_DARK), (28, 14, BLACK),
    (14, 15, BLACK), (15, 15, ICE_DARK), (16, 15, ICE), (17, 15, ICE_LIGHT), (18, 15, ICE_HIGHLIGHT), (19, 15, ICE_HIGHLIGHT), (20, 15, ICE_LIGHT), (21, 15, ICE), (22, 15, ICE_DARK), (23, 15, ICE_DARK), (24, 15, ICE_DARK), (25, 15, ICE_DARK), (26, 15, ICE_DARK), (27, 15, ICE_DARK), (28, 15, BLACK),
    (13, 16, BLACK), (14, 16, ICE_DARK), (15, 16, ICE), (16, 16, ICE_LIGHT), (17, 16, ICE_LIGHT), (18, 16, ICE_LIGHT), (19, 16, ICE_LIGHT), (20, 16, ICE), (21, 16, ICE), (22, 16, ICE_DARK), (23, 16, ICE_DARK), (24, 16, ICE_DARK), (25, 16, ICE_DARK), (26, 16, ICE_DARK), (27, 16, ICE_DARK), (28, 16, BLACK),

    # Lower section (widest)
    (12, 17, BLACK), (13, 17, ICE_DARK), (14, 17, ICE), (15, 17, ICE_LIGHT), (16, 17, ICE_LIGHT), (17, 17, ICE_LIGHT), (18, 17, ICE), (19, 17, ICE), (20, 17, ICE_DARK), (21, 17, ICE_DARK), (22, 17, ICE_DARK), (23, 17, ICE_DARK), (24, 17, ICE_DARK), (25, 17, ICE_DARK), (26, 17, ICE_DARK), (27, 17, ICE_DARK), (28, 17, BLACK),
    (11, 18, BLACK), (12, 18, ICE_DARK), (13, 18, ICE), (14, 18, ICE_LIGHT), (15, 18, ICE_LIGHT), (16, 18, ICE), (17, 18, ICE), (18, 18, ICE_DARK), (19, 18, ICE_DARK), (20, 18, ICE_DARK), (21, 18, ICE_DARK), (22, 18, ICE_DARK), (23, 18, ICE_DARK), (24, 18, ICE_DARK), (25, 18, ICE_DARK), (26, 18, ICE_DARK), (27, 18, ICE_DARK), (28, 18, BLACK),
    (10, 19, BLACK), (11, 19, ICE_DARK), (12, 19, ICE), (13, 19, ICE), (14, 19, ICE), (15, 19, ICE_DARK), (16, 19, ICE_DARK), (17, 19, ICE_DARK), (18, 19, ICE_DARK), (19, 19, ICE_DARK), (20, 19, ICE_DARK), (21, 19, ICE_DARK), (22, 19, ICE_DARK), (23, 19, ICE_DARK), (24, 19, ICE_DARK), (25, 19, ICE_DARK), (26, 19, ICE_DARK), (27, 19, ICE_DARK), (28, 19, BLACK),

    # Base (widest part)
    (9, 20, BLACK), (10, 20, ICE_DARK), (11, 20, ICE_DARK), (12, 20, ICE_DARK), (13, 20, ICE_DARK), (14, 20, ICE_DARK), (15, 20, ICE_DARK), (16, 20, ICE_DARK), (17, 20, ICE_DARK), (18, 20, ICE_DARK), (19, 20, ICE_DARK), (20, 20, ICE_DARK), (21, 20, ICE_DARK), (22, 20, ICE_DARK), (23, 20, ICE_DARK), (24, 20, ICE_DARK), (25, 20, ICE_DARK), (26, 20, ICE_DARK), (27, 20, ICE_DARK), (28, 20, ICE_DARK), (29, 20, BLACK),
    (8, 21, BLACK), (9, 21, ICE_DARK), (10, 21, ICE_DARK), (11, 21, ICE_DARK), (12, 21, ICE_DARK), (13, 21, ICE_DARK), (14, 21, ICE_DARK), (15, 21, ICE_DARK), (16, 21, ICE_DARK), (17, 21, ICE_DARK), (18, 21, ICE_DARK), (19, 21, ICE_DARK), (20, 21, ICE_DARK), (21, 21, ICE_DARK), (22, 21, ICE_DARK), (23, 21, ICE_DARK), (24, 21, ICE_DARK), (25, 21, ICE_DARK), (26, 21, ICE_DARK), (27, 21, ICE_DARK), (28, 21, ICE_DARK), (29, 21, BLACK),
    (8, 22, BLACK), (9, 22, ICE_DARK), (10, 22, ICE_DARK), (11, 22, ICE_DARK), (12, 22, ICE_DARK), (13, 22, ICE_DARK), (14, 22, ICE_DARK), (15, 22, ICE_DARK), (16, 22, ICE_DARK), (17, 22, ICE_DARK), (18, 22, ICE_DARK), (19, 22, ICE_DARK), (20, 22, ICE_DARK), (21, 22, ICE_DARK), (22, 22, ICE_DARK), (23, 22, ICE_DARK), (24, 22, ICE_DARK), (25, 22, ICE_DARK), (26, 22, ICE_DARK), (27, 22, ICE_DARK), (28, 22, ICE_DARK), (29, 22, BLACK),
    (9, 23, BLACK), (10, 23, BLACK), (11, 23, BLACK), (12, 23, BLACK), (13, 23, BLACK), (14, 23, BLACK), (15, 23, BLACK), (16, 23, BLACK), (17, 23, BLACK), (18, 23, BLACK), (19, 23, BLACK), (20, 23, BLACK), (21, 23, BLACK), (22, 23, BLACK), (23, 23, BLACK), (24, 23, BLACK), (25, 23, BLACK), (26, 23, BLACK), (27, 23, BLACK), (28, 23, BLACK),
]

# Draw all pixels
for x, y, color in pixels_to_draw:
    if 0 <= x < width and 0 <= y < height:
        pixels[x, y] = color

# Save the sprite
img.save('assets/sprites/ice.png')
print("Created ice formation sprite at assets/sprites/ice.png")
