#!/usr/bin/env python3
from PIL import Image

# Create a 40x32 pixel wolf sprite (8-bit style)
width, height = 40, 32
img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
pixels = img.load()

# Define colors (8-bit palette style)
GRAY = (120, 120, 120, 255)        # Gray fur
DARK_GRAY = (80, 80, 80, 255)     # Dark gray
LIGHT_GRAY = (160, 160, 160, 255) # Light gray
WHITE = (220, 220, 220, 255)       # White chest
BLACK = (0, 0, 0, 255)             # Outline

# Wolf pixel art (facing right, aggressive stance)
pixels_to_draw = [
    # Head/snout
    (8, 12, BLACK), (9, 12, BLACK), (10, 12, BLACK), (11, 12, BLACK),
    (7, 13, BLACK), (8, 13, GRAY), (9, 13, GRAY), (10, 13, DARK_GRAY), (11, 13, BLACK),
    (6, 14, BLACK), (7, 14, GRAY), (8, 14, LIGHT_GRAY), (9, 14, GRAY), (10, 14, BLACK), (11, 14, BLACK),
    (6, 15, BLACK), (7, 15, GRAY), (8, 15, BLACK), (9, 15, GRAY), (10, 15, DARK_GRAY), (11, 15, BLACK),
    (7, 16, BLACK), (8, 16, GRAY), (9, 16, GRAY), (10, 16, DARK_GRAY), (11, 16, BLACK),

    # Ears
    (9, 10, BLACK), (10, 10, DARK_GRAY), (11, 10, BLACK),
    (9, 11, BLACK), (10, 11, DARK_GRAY), (11, 11, DARK_GRAY), (12, 11, BLACK),
    (13, 11, BLACK), (14, 11, DARK_GRAY), (15, 11, BLACK),
    (13, 12, BLACK), (14, 12, DARK_GRAY), (15, 12, DARK_GRAY), (16, 12, BLACK),

    # Neck/shoulder
    (12, 13, BLACK), (13, 13, GRAY), (14, 13, GRAY), (15, 13, DARK_GRAY), (16, 13, BLACK),
    (12, 14, BLACK), (13, 14, GRAY), (14, 14, LIGHT_GRAY), (15, 15, GRAY), (16, 14, DARK_GRAY), (17, 14, BLACK),
    (12, 15, BLACK), (13, 15, GRAY), (14, 15, LIGHT_GRAY), (15, 15, GRAY), (16, 15, DARK_GRAY), (17, 15, BLACK),
    (12, 16, BLACK), (13, 16, GRAY), (14, 16, GRAY), (15, 16, GRAY), (16, 16, DARK_GRAY), (17, 16, BLACK),

    # Body
    (8, 17, BLACK), (9, 17, GRAY), (10, 17, GRAY), (11, 17, GRAY), (12, 17, GRAY), (13, 17, GRAY), (14, 17, GRAY), (15, 17, DARK_GRAY), (16, 17, DARK_GRAY), (17, 17, BLACK),
    (8, 18, BLACK), (9, 18, WHITE), (10, 18, WHITE), (11, 18, GRAY), (12, 18, GRAY), (13, 18, GRAY), (14, 18, GRAY), (15, 18, DARK_GRAY), (16, 18, DARK_GRAY), (17, 18, BLACK),
    (9, 19, BLACK), (10, 19, WHITE), (11, 19, WHITE), (12, 19, GRAY), (13, 19, GRAY), (14, 19, GRAY), (15, 19, DARK_GRAY), (16, 19, DARK_GRAY), (17, 19, BLACK),
    (10, 20, BLACK), (11, 20, GRAY), (12, 20, GRAY), (13, 20, GRAY), (14, 20, GRAY), (15, 20, DARK_GRAY), (16, 20, BLACK),

    # Front legs
    (9, 20, BLACK), (10, 20, GRAY), (11, 20, BLACK),
    (9, 21, BLACK), (10, 21, GRAY), (11, 21, BLACK),
    (9, 22, BLACK), (10, 22, GRAY), (11, 22, BLACK),
    (9, 23, BLACK), (10, 23, BLACK),

    (12, 20, BLACK), (13, 20, GRAY), (14, 20, BLACK),
    (12, 21, BLACK), (13, 21, GRAY), (14, 21, BLACK),
    (12, 22, BLACK), (13, 22, GRAY), (14, 22, BLACK),
    (12, 23, BLACK), (13, 23, BLACK),

    # Back legs
    (15, 21, BLACK), (16, 21, DARK_GRAY), (17, 21, BLACK),
    (15, 22, BLACK), (16, 22, DARK_GRAY), (17, 22, BLACK),
    (15, 23, BLACK), (16, 23, BLACK),

    (18, 21, BLACK), (19, 21, DARK_GRAY), (20, 21, BLACK),
    (18, 22, BLACK), (19, 22, DARK_GRAY), (20, 22, BLACK),
    (18, 23, BLACK), (19, 23, BLACK),

    # Tail
    (18, 17, BLACK), (19, 17, DARK_GRAY), (20, 17, BLACK),
    (19, 16, BLACK), (20, 16, DARK_GRAY), (21, 16, BLACK),
    (20, 15, BLACK), (21, 15, DARK_GRAY), (22, 15, BLACK),
    (21, 14, BLACK), (22, 14, BLACK),
]

# Draw all pixels
for x, y, color in pixels_to_draw:
    if 0 <= x < width and 0 <= y < height:
        pixels[x, y] = color

# Save the sprite
img.save('assets/sprites/wolf.png')
print("Created wolf sprite at assets/sprites/wolf.png")
