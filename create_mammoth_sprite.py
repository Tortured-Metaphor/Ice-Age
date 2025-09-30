#!/usr/bin/env python3
from PIL import Image

# Create a 64x56 pixel mammoth sprite (8-bit style)
width, height = 64, 56
img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
pixels = img.load()

# Define colors (8-bit palette style)
BROWN = (101, 67, 33, 255)         # Dark brown body
LIGHT_BROWN = (139, 90, 43, 255)   # Light brown
TAN = (210, 180, 140, 255)         # Tan highlights
TUSK = (240, 240, 230, 255)        # Ivory tusks
BLACK = (0, 0, 0, 255)             # Outline

# Mammoth pixel art (facing right)
pixels_to_draw = [
    # Head (left side)
    (10, 16, BLACK), (11, 16, BLACK), (12, 16, BLACK), (13, 16, BLACK),
    (9, 17, BLACK), (10, 17, BROWN), (11, 17, BROWN), (12, 17, BROWN), (13, 17, BLACK),
    (8, 18, BLACK), (9, 18, BROWN), (10, 18, LIGHT_BROWN), (11, 18, BROWN), (12, 18, BROWN), (13, 18, BLACK),
    (8, 19, BLACK), (9, 19, BROWN), (10, 19, LIGHT_BROWN), (11, 19, BLACK), (12, 19, BROWN), (13, 19, BLACK),
    (8, 20, BLACK), (9, 20, BROWN), (10, 20, LIGHT_BROWN), (11, 20, BROWN), (12, 20, BROWN), (13, 20, BLACK),

    # Trunk
    (7, 21, BLACK), (8, 21, BROWN), (9, 21, BROWN), (10, 21, BROWN), (11, 21, BLACK),
    (6, 22, BLACK), (7, 22, BROWN), (8, 22, BROWN), (9, 22, BROWN), (10, 22, BLACK),
    (5, 23, BLACK), (6, 23, BROWN), (7, 23, BROWN), (8, 23, BROWN), (9, 23, BLACK),
    (5, 24, BLACK), (6, 24, BROWN), (7, 24, BROWN), (8, 24, BLACK),
    (5, 25, BLACK), (6, 25, BROWN), (7, 25, BLACK),
    (6, 26, BLACK), (7, 26, BLACK),

    # Tusks
    (12, 22, BLACK), (13, 22, TUSK), (14, 22, BLACK),
    (13, 23, BLACK), (14, 23, TUSK), (15, 23, BLACK),
    (14, 24, BLACK), (15, 24, TUSK), (16, 24, BLACK),
    (15, 25, BLACK), (16, 25, TUSK), (17, 25, BLACK),
    (16, 26, BLACK), (17, 26, BLACK),

    # Body (main mass)
    (14, 16, BLACK), (15, 16, BROWN), (16, 16, BROWN), (17, 16, BROWN), (18, 16, BROWN), (19, 16, BROWN), (20, 16, BROWN), (21, 16, BLACK),
    (14, 17, BLACK), (15, 17, BROWN), (16, 17, LIGHT_BROWN), (17, 17, LIGHT_BROWN), (18, 17, LIGHT_BROWN), (19, 17, BROWN), (20, 17, BROWN), (21, 17, BLACK),
    (14, 18, BLACK), (15, 18, BROWN), (16, 18, LIGHT_BROWN), (17, 18, TAN), (18, 18, LIGHT_BROWN), (19, 19, BROWN), (20, 18, BROWN), (21, 18, BLACK),
    (14, 19, BLACK), (15, 19, BROWN), (16, 19, LIGHT_BROWN), (17, 19, LIGHT_BROWN), (18, 19, LIGHT_BROWN), (19, 19, BROWN), (20, 19, BROWN), (21, 19, BLACK),
    (14, 20, BLACK), (15, 20, BROWN), (16, 20, BROWN), (17, 20, BROWN), (18, 20, BROWN), (19, 20, BROWN), (20, 20, BROWN), (21, 20, BLACK),

    # Back hump
    (16, 14, BLACK), (17, 14, BLACK), (18, 14, BLACK), (19, 14, BLACK),
    (15, 15, BLACK), (16, 15, BROWN), (17, 15, LIGHT_BROWN), (18, 15, LIGHT_BROWN), (19, 15, BROWN), (20, 15, BLACK),

    # Lower body/belly
    (9, 21, BLACK), (10, 21, BROWN), (11, 21, BROWN), (12, 21, BROWN), (13, 21, BROWN), (14, 21, BROWN), (15, 21, BROWN), (16, 21, BROWN), (17, 21, BROWN), (18, 21, BROWN), (19, 21, BLACK),
    (10, 22, BLACK), (11, 22, BROWN), (12, 22, BROWN), (13, 22, BROWN), (14, 22, BROWN), (15, 22, BROWN), (16, 22, BROWN), (17, 22, BROWN), (18, 22, BROWN), (19, 22, BLACK),
    (11, 23, BLACK), (12, 23, BROWN), (13, 23, BROWN), (14, 23, BROWN), (15, 23, BROWN), (16, 23, BROWN), (17, 23, BROWN), (18, 23, BROWN), (19, 23, BLACK),
    (11, 24, BLACK), (12, 24, BROWN), (13, 24, BROWN), (14, 24, BROWN), (15, 24, BROWN), (16, 24, BROWN), (17, 24, BROWN), (18, 24, BLACK),
    (11, 25, BLACK), (12, 25, BROWN), (13, 25, BROWN), (14, 25, BROWN), (15, 25, BROWN), (16, 25, BROWN), (17, 25, BLACK),

    # Legs
    # Front left leg
    (10, 26, BLACK), (11, 26, BROWN), (12, 26, BLACK),
    (10, 27, BLACK), (11, 27, BROWN), (12, 27, BLACK),
    (10, 28, BLACK), (11, 28, BROWN), (12, 28, BLACK),
    (10, 29, BLACK), (11, 29, BROWN), (12, 29, BLACK),
    (10, 30, BLACK), (11, 30, BLACK),

    # Front right leg
    (13, 26, BLACK), (14, 26, BROWN), (15, 26, BLACK),
    (13, 27, BLACK), (14, 27, BROWN), (15, 27, BLACK),
    (13, 28, BLACK), (14, 28, BROWN), (15, 28, BLACK),
    (13, 29, BLACK), (14, 29, BROWN), (15, 29, BLACK),
    (13, 30, BLACK), (14, 30, BLACK),

    # Back left leg
    (16, 26, BLACK), (17, 26, BROWN), (18, 26, BLACK),
    (16, 27, BLACK), (17, 27, BROWN), (18, 27, BLACK),
    (16, 28, BLACK), (17, 28, BROWN), (18, 28, BLACK),
    (16, 29, BLACK), (17, 29, BROWN), (18, 29, BLACK),
    (16, 30, BLACK), (17, 30, BLACK),

    # Back right leg (partially hidden)
    (19, 27, BLACK), (20, 27, BROWN), (21, 27, BLACK),
    (19, 28, BLACK), (20, 28, BROWN), (21, 28, BLACK),
    (19, 29, BLACK), (20, 29, BROWN), (21, 29, BLACK),
    (19, 30, BLACK), (20, 30, BLACK),

    # Tail
    (21, 18, BLACK), (22, 18, BROWN), (23, 18, BLACK),
    (22, 19, BLACK), (23, 19, BROWN), (24, 19, BLACK),
    (23, 20, BLACK), (24, 20, BROWN), (25, 20, BLACK),
    (24, 21, BLACK), (25, 21, BLACK),
]

# Draw all pixels
for x, y, color in pixels_to_draw:
    if 0 <= x < width and 0 <= y < height:
        pixels[x, y] = color

# Save the sprite
img.save('assets/sprites/mammoth.png')
print("Created mammoth sprite at assets/sprites/mammoth.png")
