#!/usr/bin/env python3
from PIL import Image

# Create a 32x48 pixel caveman sprite (8-bit style)
width, height = 32, 48
img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
pixels = img.load()

# Define colors (8-bit palette style)
SKIN = (210, 180, 140, 255)      # Tan skin
HAIR = (101, 67, 33, 255)         # Dark brown hair
CLOTH = (139, 90, 43, 255)        # Brown cloth/fur
SPEAR_WOOD = (160, 120, 80, 255)  # Light brown wood
SPEAR_STONE = (128, 128, 128, 255) # Gray stone
BLACK = (0, 0, 0, 255)            # Outline
BEARD = (80, 50, 20, 255)         # Dark brown beard

# Caveman pixel art (facing right, holding spear)
# Format: (x, y, color)
pixels_to_draw = [
    # Head outline (rows 8-20)
    # Hair/head
    (12, 8, BLACK), (13, 8, BLACK), (14, 8, BLACK), (15, 8, BLACK), (16, 8, BLACK),
    (11, 9, BLACK), (12, 9, HAIR), (13, 9, HAIR), (14, 9, HAIR), (15, 9, HAIR), (16, 9, BLACK),
    (10, 10, BLACK), (11, 10, HAIR), (12, 10, HAIR), (13, 10, HAIR), (14, 10, HAIR), (15, 10, HAIR), (16, 10, BLACK),
    (10, 11, BLACK), (11, 11, HAIR), (12, 11, SKIN), (13, 11, SKIN), (14, 11, SKIN), (15, 11, HAIR), (16, 11, BLACK),

    # Face
    (10, 12, BLACK), (11, 12, SKIN), (12, 12, SKIN), (13, 12, BLACK), (14, 12, SKIN), (15, 12, SKIN), (16, 12, BLACK),
    (10, 13, BLACK), (11, 13, SKIN), (12, 13, SKIN), (13, 13, SKIN), (14, 13, SKIN), (15, 13, SKIN), (16, 13, BLACK),
    (10, 14, BLACK), (11, 14, SKIN), (12, 14, SKIN), (13, 14, SKIN), (14, 14, SKIN), (15, 14, SKIN), (16, 14, BLACK),

    # Beard
    (10, 15, BLACK), (11, 15, BEARD), (12, 15, BEARD), (13, 15, BEARD), (14, 15, BEARD), (15, 15, BEARD), (16, 15, BLACK),
    (10, 16, BLACK), (11, 16, BEARD), (12, 16, BEARD), (13, 16, BEARD), (14, 16, BEARD), (15, 16, BEARD), (16, 16, BLACK),
    (11, 17, BLACK), (12, 17, BEARD), (13, 17, BEARD), (14, 17, BEARD), (15, 17, BLACK),
    (12, 18, BLACK), (13, 18, BLACK), (14, 18, BLACK),

    # Neck
    (12, 19, BLACK), (13, 19, SKIN), (14, 19, BLACK),

    # Body with fur cloth (rows 20-35)
    (11, 20, BLACK), (12, 20, BLACK), (13, 20, CLOTH), (14, 20, BLACK), (15, 20, BLACK),
    (10, 21, BLACK), (11, 21, CLOTH), (12, 21, CLOTH), (13, 21, CLOTH), (14, 21, CLOTH), (15, 21, BLACK),
    (9, 22, BLACK), (10, 22, CLOTH), (11, 22, CLOTH), (12, 22, CLOTH), (13, 22, CLOTH), (14, 22, CLOTH), (15, 22, BLACK),
    (9, 23, BLACK), (10, 23, CLOTH), (11, 23, CLOTH), (12, 23, CLOTH), (13, 23, CLOTH), (14, 23, CLOTH), (15, 23, BLACK),
    (9, 24, BLACK), (10, 24, CLOTH), (11, 24, CLOTH), (12, 24, CLOTH), (13, 24, CLOTH), (14, 24, CLOTH), (15, 24, BLACK),
    (9, 25, BLACK), (10, 25, CLOTH), (11, 25, CLOTH), (12, 25, CLOTH), (13, 25, CLOTH), (14, 25, CLOTH), (15, 25, BLACK),
    (9, 26, BLACK), (10, 26, CLOTH), (11, 26, CLOTH), (12, 26, CLOTH), (13, 26, CLOTH), (14, 26, CLOTH), (15, 26, BLACK),

    # Left arm (holding spear)
    (8, 23, BLACK), (7, 23, SKIN), (6, 23, BLACK),
    (7, 24, BLACK), (6, 24, SKIN), (5, 24, SKIN), (4, 24, BLACK),
    (6, 25, BLACK), (5, 25, SKIN), (4, 25, SKIN), (3, 25, BLACK),

    # Right arm
    (16, 23, BLACK), (17, 23, SKIN), (18, 23, BLACK),
    (17, 24, BLACK), (18, 24, SKIN), (19, 24, SKIN), (20, 24, BLACK),
    (18, 25, BLACK), (19, 25, SKIN), (20, 25, SKIN), (21, 25, BLACK),

    # Waist
    (9, 27, BLACK), (10, 27, CLOTH), (11, 27, CLOTH), (12, 27, CLOTH), (13, 27, CLOTH), (14, 27, CLOTH), (15, 27, BLACK),
    (10, 28, BLACK), (11, 28, CLOTH), (12, 28, CLOTH), (13, 28, CLOTH), (14, 28, BLACK),

    # Legs
    # Left leg
    (10, 29, BLACK), (11, 29, SKIN), (12, 29, BLACK),
    (10, 30, BLACK), (11, 30, SKIN), (12, 30, BLACK),
    (10, 31, BLACK), (11, 31, SKIN), (12, 31, BLACK),
    (10, 32, BLACK), (11, 32, SKIN), (12, 32, BLACK),
    (10, 33, BLACK), (11, 33, SKIN), (12, 33, BLACK),
    (10, 34, BLACK), (11, 34, SKIN), (12, 34, BLACK),
    (10, 35, BLACK), (11, 35, SKIN), (12, 35, BLACK),
    (10, 36, BLACK), (11, 36, SKIN), (12, 36, BLACK),

    # Right leg
    (13, 29, BLACK), (14, 29, SKIN), (15, 29, BLACK),
    (13, 30, BLACK), (14, 30, SKIN), (15, 30, BLACK),
    (13, 31, BLACK), (14, 31, SKIN), (15, 31, BLACK),
    (13, 32, BLACK), (14, 32, SKIN), (15, 32, BLACK),
    (13, 33, BLACK), (14, 33, SKIN), (15, 33, BLACK),
    (13, 34, BLACK), (14, 34, SKIN), (15, 34, BLACK),
    (13, 35, BLACK), (14, 35, SKIN), (15, 35, BLACK),
    (13, 36, BLACK), (14, 36, SKIN), (15, 36, BLACK),

    # Feet
    (9, 37, BLACK), (10, 37, BLACK), (11, 37, BLACK), (12, 37, BLACK), (13, 37, BLACK),
    (13, 37, BLACK), (14, 37, BLACK), (15, 37, BLACK), (16, 37, BLACK),

    # Spear (held in left hand, perfectly straight vertical shaft)
    # Spear shaft - straight line at x=3
    (3, 25, BLACK), (2, 25, BLACK),  # Hand grip area
    (3, 24, BLACK), (2, 24, SPEAR_WOOD),
    (2, 23, BLACK), (3, 23, SPEAR_WOOD),
    (3, 22, BLACK), (2, 22, SPEAR_WOOD),
    (2, 21, BLACK), (3, 21, SPEAR_WOOD),
    (3, 20, BLACK), (2, 20, SPEAR_WOOD),
    (2, 19, BLACK), (3, 19, SPEAR_WOOD),
    (3, 18, BLACK), (2, 18, SPEAR_WOOD),
    (2, 17, BLACK), (3, 17, SPEAR_WOOD),
    (3, 16, BLACK), (2, 16, SPEAR_WOOD),
    (2, 15, BLACK), (3, 15, SPEAR_WOOD),
    (3, 14, BLACK), (2, 14, SPEAR_WOOD),
    (2, 13, BLACK), (3, 13, SPEAR_WOOD),
    (3, 12, BLACK), (2, 12, SPEAR_WOOD),
    (2, 11, BLACK), (3, 11, SPEAR_WOOD),
    (3, 10, BLACK), (2, 10, SPEAR_WOOD),
    (2, 9, BLACK), (3, 9, SPEAR_WOOD),
    (3, 8, BLACK), (2, 8, SPEAR_WOOD),
    (2, 7, BLACK), (3, 7, SPEAR_WOOD),

    # Spear tip (stone) - diamond shape
    (2, 6, BLACK), (3, 6, BLACK),
    (1, 5, BLACK), (2, 5, SPEAR_STONE), (3, 5, BLACK),
    (1, 4, BLACK), (2, 4, SPEAR_STONE), (3, 4, SPEAR_STONE), (4, 4, BLACK),
    (2, 3, BLACK), (3, 3, SPEAR_STONE), (4, 3, BLACK),
    (3, 2, BLACK), (4, 2, BLACK),
]

# Draw all pixels
for x, y, color in pixels_to_draw:
    if 0 <= x < width and 0 <= y < height:
        pixels[x, y] = color

# Save the sprite
img.save('assets/sprites/caveman.png')
print("Created caveman sprite with straight spear at assets/sprites/caveman.png")
