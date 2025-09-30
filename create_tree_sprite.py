#!/usr/bin/env python3
from PIL import Image

# Create a 48x64 pixel pine tree sprite (8-bit style)
width, height = 48, 64
img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
pixels = img.load()

# Define colors (8-bit palette style)
DARK_GREEN = (34, 139, 34, 255)    # Dark green for pine
GREEN = (60, 179, 113, 255)         # Medium green
LIGHT_GREEN = (144, 238, 144, 255)  # Light green highlights
TRUNK = (101, 67, 33, 255)          # Brown trunk
DARK_TRUNK = (70, 40, 20, 255)      # Dark brown for shading
BLACK = (0, 0, 0, 255)              # Outline

# Pine tree pixel art (classic triangular shape)
pixels_to_draw = [
    # Top point of tree
    (24, 8, BLACK), (23, 8, BLACK), (25, 8, BLACK),
    (24, 9, GREEN),
    (23, 9, BLACK), (24, 10, GREEN), (25, 9, BLACK),
    (23, 10, GREEN), (25, 10, GREEN),

    # First layer (small)
    (22, 11, BLACK), (23, 11, DARK_GREEN), (24, 11, GREEN), (25, 11, DARK_GREEN), (26, 11, BLACK),
    (21, 12, BLACK), (22, 12, DARK_GREEN), (23, 12, GREEN), (24, 12, LIGHT_GREEN), (25, 12, GREEN), (26, 12, DARK_GREEN), (27, 12, BLACK),
    (20, 13, BLACK), (21, 13, DARK_GREEN), (22, 13, GREEN), (23, 13, GREEN), (24, 13, LIGHT_GREEN), (25, 13, GREEN), (26, 13, GREEN), (27, 13, DARK_GREEN), (28, 13, BLACK),

    # Indent
    (23, 14, BLACK), (24, 14, DARK_GREEN), (25, 14, DARK_GREEN), (26, 14, BLACK),

    # Second layer (medium)
    (22, 15, BLACK), (23, 15, DARK_GREEN), (24, 15, GREEN), (25, 15, GREEN), (26, 15, DARK_GREEN), (27, 15, BLACK),
    (21, 16, BLACK), (22, 16, DARK_GREEN), (23, 16, GREEN), (24, 16, LIGHT_GREEN), (25, 16, GREEN), (26, 16, GREEN), (27, 16, DARK_GREEN), (28, 16, BLACK),
    (20, 17, BLACK), (21, 17, DARK_GREEN), (22, 17, GREEN), (23, 17, GREEN), (24, 17, LIGHT_GREEN), (25, 17, LIGHT_GREEN), (26, 17, GREEN), (27, 17, GREEN), (28, 17, DARK_GREEN), (29, 17, BLACK),
    (19, 18, BLACK), (20, 18, DARK_GREEN), (21, 18, GREEN), (22, 18, GREEN), (23, 18, GREEN), (24, 18, LIGHT_GREEN), (25, 18, GREEN), (26, 18, GREEN), (27, 18, GREEN), (28, 18, GREEN), (29, 18, DARK_GREEN), (30, 18, BLACK),
    (18, 19, BLACK), (19, 19, DARK_GREEN), (20, 19, DARK_GREEN), (21, 19, GREEN), (22, 19, GREEN), (23, 19, GREEN), (24, 19, GREEN), (25, 19, GREEN), (26, 19, GREEN), (27, 19, GREEN), (28, 19, GREEN), (29, 19, DARK_GREEN), (30, 19, DARK_GREEN), (31, 19, BLACK),

    # Indent
    (23, 20, BLACK), (24, 20, DARK_GREEN), (25, 20, DARK_GREEN), (26, 20, BLACK),

    # Third layer (large)
    (22, 21, BLACK), (23, 21, DARK_GREEN), (24, 21, GREEN), (25, 21, GREEN), (26, 21, DARK_GREEN), (27, 21, BLACK),
    (21, 22, BLACK), (22, 22, DARK_GREEN), (23, 22, GREEN), (24, 22, LIGHT_GREEN), (25, 22, GREEN), (26, 22, GREEN), (27, 22, DARK_GREEN), (28, 22, BLACK),
    (20, 23, BLACK), (21, 23, DARK_GREEN), (22, 23, GREEN), (23, 23, GREEN), (24, 23, LIGHT_GREEN), (25, 23, LIGHT_GREEN), (26, 23, GREEN), (27, 23, GREEN), (28, 23, DARK_GREEN), (29, 23, BLACK),
    (19, 24, BLACK), (20, 24, DARK_GREEN), (21, 24, GREEN), (22, 24, GREEN), (23, 24, GREEN), (24, 24, LIGHT_GREEN), (25, 24, GREEN), (26, 24, GREEN), (27, 24, GREEN), (28, 24, GREEN), (29, 24, DARK_GREEN), (30, 24, BLACK),
    (18, 25, BLACK), (19, 25, DARK_GREEN), (20, 25, GREEN), (21, 25, GREEN), (22, 25, GREEN), (23, 25, GREEN), (24, 25, GREEN), (25, 25, GREEN), (26, 25, GREEN), (27, 25, GREEN), (28, 25, GREEN), (29, 25, GREEN), (30, 25, DARK_GREEN), (31, 25, BLACK),
    (17, 26, BLACK), (18, 26, DARK_GREEN), (19, 26, DARK_GREEN), (20, 26, GREEN), (21, 26, GREEN), (22, 26, GREEN), (23, 26, GREEN), (24, 26, GREEN), (25, 26, GREEN), (26, 26, GREEN), (27, 26, GREEN), (28, 26, GREEN), (29, 26, GREEN), (30, 26, DARK_GREEN), (31, 26, DARK_GREEN), (32, 26, BLACK),
    (16, 27, BLACK), (17, 27, DARK_GREEN), (18, 27, DARK_GREEN), (19, 27, DARK_GREEN), (20, 27, GREEN), (21, 27, GREEN), (22, 27, GREEN), (23, 27, GREEN), (24, 27, GREEN), (25, 27, GREEN), (26, 27, GREEN), (27, 27, GREEN), (28, 27, GREEN), (29, 27, GREEN), (30, 27, DARK_GREEN), (31, 27, DARK_GREEN), (32, 27, DARK_GREEN), (33, 27, BLACK),

    # Bottom indent
    (23, 28, BLACK), (24, 28, DARK_GREEN), (25, 28, DARK_GREEN), (26, 28, BLACK),

    # Fourth layer (largest)
    (21, 29, BLACK), (22, 29, DARK_GREEN), (23, 29, GREEN), (24, 29, GREEN), (25, 29, GREEN), (26, 29, GREEN), (27, 29, DARK_GREEN), (28, 29, BLACK),
    (20, 30, BLACK), (21, 30, DARK_GREEN), (22, 30, GREEN), (23, 30, GREEN), (24, 30, LIGHT_GREEN), (25, 30, GREEN), (26, 30, GREEN), (27, 30, GREEN), (28, 30, DARK_GREEN), (29, 30, BLACK),
    (19, 31, BLACK), (20, 31, DARK_GREEN), (21, 31, GREEN), (22, 31, GREEN), (23, 31, GREEN), (24, 31, LIGHT_GREEN), (25, 31, LIGHT_GREEN), (26, 31, GREEN), (27, 31, GREEN), (28, 31, GREEN), (29, 31, DARK_GREEN), (30, 31, BLACK),
    (18, 32, BLACK), (19, 32, DARK_GREEN), (20, 32, GREEN), (21, 32, GREEN), (22, 32, GREEN), (23, 32, GREEN), (24, 32, LIGHT_GREEN), (25, 32, GREEN), (26, 32, GREEN), (27, 32, GREEN), (28, 32, GREEN), (29, 32, GREEN), (30, 32, DARK_GREEN), (31, 32, BLACK),
    (17, 33, BLACK), (18, 33, DARK_GREEN), (19, 33, GREEN), (20, 33, GREEN), (21, 33, GREEN), (22, 33, GREEN), (23, 33, GREEN), (24, 33, GREEN), (25, 33, GREEN), (26, 33, GREEN), (27, 33, GREEN), (28, 33, GREEN), (29, 33, GREEN), (30, 33, GREEN), (31, 33, DARK_GREEN), (32, 33, BLACK),
    (16, 34, BLACK), (17, 34, DARK_GREEN), (18, 34, DARK_GREEN), (19, 34, GREEN), (20, 34, GREEN), (21, 34, GREEN), (22, 34, GREEN), (23, 34, GREEN), (24, 34, GREEN), (25, 34, GREEN), (26, 34, GREEN), (27, 34, GREEN), (28, 34, GREEN), (29, 34, GREEN), (30, 34, GREEN), (31, 34, DARK_GREEN), (32, 34, DARK_GREEN), (33, 34, BLACK),
    (15, 35, BLACK), (16, 35, DARK_GREEN), (17, 35, DARK_GREEN), (18, 35, DARK_GREEN), (19, 35, GREEN), (20, 35, GREEN), (21, 35, GREEN), (22, 35, GREEN), (23, 35, GREEN), (24, 35, GREEN), (25, 35, GREEN), (26, 35, GREEN), (27, 35, GREEN), (28, 35, GREEN), (29, 35, GREEN), (30, 35, GREEN), (31, 35, DARK_GREEN), (32, 35, DARK_GREEN), (33, 35, DARK_GREEN), (34, 35, BLACK),
    (14, 36, BLACK), (15, 36, DARK_GREEN), (16, 36, DARK_GREEN), (17, 36, DARK_GREEN), (18, 36, DARK_GREEN), (19, 36, DARK_GREEN), (20, 36, GREEN), (21, 36, GREEN), (22, 36, GREEN), (23, 36, GREEN), (24, 36, GREEN), (25, 36, GREEN), (26, 36, GREEN), (27, 36, GREEN), (28, 36, GREEN), (29, 36, GREEN), (30, 36, DARK_GREEN), (31, 36, DARK_GREEN), (32, 36, DARK_GREEN), (33, 36, DARK_GREEN), (34, 36, DARK_GREEN), (35, 36, BLACK),

    # Trunk
    (22, 37, BLACK), (23, 37, BLACK), (24, 37, BLACK), (25, 37, BLACK), (26, 37, BLACK), (27, 37, BLACK),
    (22, 38, BLACK), (23, 38, DARK_TRUNK), (24, 38, TRUNK), (25, 38, TRUNK), (26, 38, DARK_TRUNK), (27, 38, BLACK),
    (22, 39, BLACK), (23, 39, DARK_TRUNK), (24, 39, TRUNK), (25, 39, TRUNK), (26, 39, DARK_TRUNK), (27, 39, BLACK),
    (22, 40, BLACK), (23, 40, DARK_TRUNK), (24, 40, TRUNK), (25, 40, TRUNK), (26, 40, DARK_TRUNK), (27, 40, BLACK),
    (22, 41, BLACK), (23, 41, DARK_TRUNK), (24, 41, TRUNK), (25, 41, TRUNK), (26, 41, DARK_TRUNK), (27, 41, BLACK),
    (22, 42, BLACK), (23, 42, DARK_TRUNK), (24, 42, TRUNK), (25, 42, TRUNK), (26, 42, DARK_TRUNK), (27, 42, BLACK),
    (21, 43, BLACK), (22, 43, BLACK), (23, 43, DARK_TRUNK), (24, 43, TRUNK), (25, 43, TRUNK), (26, 43, DARK_TRUNK), (27, 43, BLACK), (28, 43, BLACK),
    (21, 44, BLACK), (22, 44, DARK_TRUNK), (23, 44, DARK_TRUNK), (24, 44, TRUNK), (25, 44, TRUNK), (26, 44, DARK_TRUNK), (27, 44, DARK_TRUNK), (28, 44, BLACK),
    (20, 45, BLACK), (21, 45, BLACK), (22, 45, DARK_TRUNK), (23, 45, DARK_TRUNK), (24, 45, TRUNK), (25, 45, TRUNK), (26, 45, DARK_TRUNK), (27, 45, DARK_TRUNK), (28, 45, BLACK), (29, 45, BLACK),
]

# Draw all pixels
for x, y, color in pixels_to_draw:
    if 0 <= x < width and 0 <= y < height:
        pixels[x, y] = color

# Save the sprite
img.save('assets/sprites/tree.png')
print("Created tree sprite at assets/sprites/tree.png")
