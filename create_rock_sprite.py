#!/usr/bin/env python3
from PIL import Image

# Create a 40x32 pixel rock/boulder sprite (8-bit style)
width, height = 40, 32
img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
pixels = img.load()

# Define colors (8-bit palette style)
DARK_GRAY = (80, 80, 80, 255)
GRAY = (120, 120, 120, 255)
LIGHT_GRAY = (160, 160, 160, 255)
HIGHLIGHT = (200, 200, 200, 255)
BLACK = (0, 0, 0, 255)

# Boulder pixel art (roughly round/oval shape)
pixels_to_draw = [
    # Top
    (18, 4, BLACK), (19, 4, BLACK), (20, 4, BLACK), (21, 4, BLACK), (22, 4, BLACK),
    (16, 5, BLACK), (17, 5, DARK_GRAY), (18, 5, GRAY), (19, 5, GRAY), (20, 5, LIGHT_GRAY), (21, 5, GRAY), (22, 5, GRAY), (23, 5, BLACK),
    (14, 6, BLACK), (15, 6, DARK_GRAY), (16, 6, GRAY), (17, 6, GRAY), (18, 6, LIGHT_GRAY), (19, 6, HIGHLIGHT), (20, 6, HIGHLIGHT), (21, 6, LIGHT_GRAY), (22, 6, GRAY), (23, 6, GRAY), (24, 6, BLACK),

    # Upper middle
    (13, 7, BLACK), (14, 7, DARK_GRAY), (15, 7, GRAY), (16, 7, GRAY), (17, 7, LIGHT_GRAY), (18, 7, HIGHLIGHT), (19, 7, HIGHLIGHT), (20, 7, HIGHLIGHT), (21, 7, LIGHT_GRAY), (22, 7, LIGHT_GRAY), (23, 7, GRAY), (24, 7, GRAY), (25, 7, BLACK),
    (12, 8, BLACK), (13, 8, DARK_GRAY), (14, 8, GRAY), (15, 8, GRAY), (16, 8, LIGHT_GRAY), (17, 8, HIGHLIGHT), (18, 8, HIGHLIGHT), (19, 8, HIGHLIGHT), (20, 8, LIGHT_GRAY), (21, 8, LIGHT_GRAY), (22, 8, GRAY), (23, 8, GRAY), (24, 8, GRAY), (25, 8, DARK_GRAY), (26, 8, BLACK),
    (11, 9, BLACK), (12, 9, DARK_GRAY), (13, 9, GRAY), (14, 9, GRAY), (15, 9, LIGHT_GRAY), (16, 9, LIGHT_GRAY), (17, 9, HIGHLIGHT), (18, 9, LIGHT_GRAY), (19, 9, LIGHT_GRAY), (20, 9, GRAY), (21, 9, GRAY), (22, 9, GRAY), (23, 9, GRAY), (24, 9, DARK_GRAY), (25, 9, DARK_GRAY), (26, 9, BLACK),

    # Middle
    (10, 10, BLACK), (11, 10, DARK_GRAY), (12, 10, GRAY), (13, 10, GRAY), (14, 10, LIGHT_GRAY), (15, 10, LIGHT_GRAY), (16, 10, LIGHT_GRAY), (17, 10, LIGHT_GRAY), (18, 10, GRAY), (19, 10, GRAY), (20, 10, GRAY), (21, 10, GRAY), (22, 10, DARK_GRAY), (23, 10, DARK_GRAY), (24, 10, DARK_GRAY), (25, 10, DARK_GRAY), (26, 10, DARK_GRAY), (27, 10, BLACK),
    (9, 11, BLACK), (10, 11, DARK_GRAY), (11, 11, GRAY), (12, 11, GRAY), (13, 11, LIGHT_GRAY), (14, 11, LIGHT_GRAY), (15, 11, GRAY), (16, 11, GRAY), (17, 11, GRAY), (18, 11, GRAY), (19, 11, GRAY), (20, 11, DARK_GRAY), (21, 11, DARK_GRAY), (22, 11, DARK_GRAY), (23, 11, DARK_GRAY), (24, 11, DARK_GRAY), (25, 11, DARK_GRAY), (26, 11, DARK_GRAY), (27, 11, BLACK),
    (9, 12, BLACK), (10, 12, DARK_GRAY), (11, 12, GRAY), (12, 12, GRAY), (13, 12, GRAY), (14, 12, GRAY), (15, 12, GRAY), (16, 12, GRAY), (17, 12, GRAY), (18, 12, DARK_GRAY), (19, 12, DARK_GRAY), (20, 12, DARK_GRAY), (21, 12, DARK_GRAY), (22, 12, DARK_GRAY), (23, 12, DARK_GRAY), (24, 12, DARK_GRAY), (25, 12, DARK_GRAY), (26, 12, DARK_GRAY), (27, 12, BLACK),

    # Lower middle
    (9, 13, BLACK), (10, 13, DARK_GRAY), (11, 13, GRAY), (12, 13, GRAY), (13, 13, GRAY), (14, 13, GRAY), (15, 13, GRAY), (16, 13, DARK_GRAY), (17, 13, DARK_GRAY), (18, 13, DARK_GRAY), (19, 13, DARK_GRAY), (20, 13, DARK_GRAY), (21, 13, DARK_GRAY), (22, 13, DARK_GRAY), (23, 13, DARK_GRAY), (24, 13, DARK_GRAY), (25, 13, DARK_GRAY), (26, 13, BLACK),
    (10, 14, BLACK), (11, 14, DARK_GRAY), (12, 14, GRAY), (13, 14, GRAY), (14, 14, GRAY), (15, 14, DARK_GRAY), (16, 14, DARK_GRAY), (17, 14, DARK_GRAY), (18, 14, DARK_GRAY), (19, 14, DARK_GRAY), (20, 14, DARK_GRAY), (21, 14, DARK_GRAY), (22, 14, DARK_GRAY), (23, 14, DARK_GRAY), (24, 14, DARK_GRAY), (25, 14, BLACK),
    (11, 15, BLACK), (12, 15, DARK_GRAY), (13, 15, GRAY), (14, 15, DARK_GRAY), (15, 15, DARK_GRAY), (16, 15, DARK_GRAY), (17, 15, DARK_GRAY), (18, 15, DARK_GRAY), (19, 15, DARK_GRAY), (20, 15, DARK_GRAY), (21, 15, DARK_GRAY), (22, 15, DARK_GRAY), (23, 15, DARK_GRAY), (24, 15, BLACK),

    # Bottom
    (12, 16, BLACK), (13, 16, DARK_GRAY), (14, 16, DARK_GRAY), (15, 16, DARK_GRAY), (16, 16, DARK_GRAY), (17, 16, DARK_GRAY), (18, 16, DARK_GRAY), (19, 16, DARK_GRAY), (20, 16, DARK_GRAY), (21, 16, DARK_GRAY), (22, 16, DARK_GRAY), (23, 16, BLACK),
    (13, 17, BLACK), (14, 17, DARK_GRAY), (15, 17, DARK_GRAY), (16, 17, DARK_GRAY), (17, 17, DARK_GRAY), (18, 17, DARK_GRAY), (19, 17, DARK_GRAY), (20, 17, DARK_GRAY), (21, 17, DARK_GRAY), (22, 17, BLACK),
    (14, 18, BLACK), (15, 18, BLACK), (16, 18, BLACK), (17, 18, BLACK), (18, 18, BLACK), (19, 18, BLACK), (20, 18, BLACK), (21, 18, BLACK),
]

# Draw all pixels
for x, y, color in pixels_to_draw:
    if 0 <= x < width and 0 <= y < height:
        pixels[x, y] = color

# Save the sprite
img.save('assets/sprites/rock.png')
print("Created rock sprite at assets/sprites/rock.png")
