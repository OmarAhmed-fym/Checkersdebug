import pygame

# --- Window & Layout Dimensions ---
SQUARE_SIZE = 640
HUD_HEIGHT = 0
WIDTH = BOARD_SIZE
HEIGHT = BOARD_SIZE + HUD_HEIGHT

# --- Single Board & Piece Theme ---
THEME = {
    "bg": (34, 28, 24), # backgorund color
    "light_sq": (238, 216, 192), # light square color
    "dark_sq": (139, 90, 43),   # dark square color
    "black": (34, 32, 32),  # black pieces
    "white": (245, 242, 235), # white pieces
    "outline": (18, 16, 14), # selected outline
    "accent": (255, 205, 50), # gold accent color for font and highlight
    "valid": (65, 195, 95), # "green " every valid move
    "btn": (92, 64, 42),
    "btn_hover": (126, 88, 58),
    "text": (245, 240, 232),
}

# --- MiniMax depth (difficulty) --- #
DIFFICULTY_DEPTHS = {
    "Easy": 1,
    "Medium": 2,
    "Hard": 4,
}


def load_fonts():
    return {
        "title": pygame.font.SysFont("arial", 52, bold=True),
        "heading": pygame.font.SysFont("arial", 32, bold=True),
        "body": pygame.font.SysFont("arial", 22, bold=True),
        "small": pygame.font.SysFont("arial", 18),
    }