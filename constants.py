import pyxel


# Board and sprite dimensions
CHEF_SPRITE_SIZE = 16
TILE_SIZE = 16
BOARD_WIDTH = 192
BOARD_HEIGHT = 176
BOARD_TOP_Y = 32

# Chef movement lanes
UPPER_CHEF_Y_LIMITS = (48, 96)
LOWER_CHEF_Y_LIMITS = (112, 160)
BLOCKED_CHEF_ROWS = frozenset({0, 4, 8})

# Pyxel drawing settings
TRANSPARENT_COLOR = 14
BACKGROUND_IMAGE_BANK = 2

# Service settings
FPS = 30
SERVICE_SECONDS = 180
SERVICE_FRAMES = SERVICE_SECONDS * FPS
FIRST_ORDER_SECONDS = 3
FIRST_ORDER_FRAMES = FIRST_ORDER_SECONDS * FPS
MAX_WAITING_ORDERS = 3
MAX_FAILURES = 3
MAX_VISIBLE_ORDERS = 3
MAX_GAMES = 3

# Ingredient sprites: (image_bank, source_x, source_y, width, height)
POS_PLATE = (1, 48, 32, 16, 16)

POS_CHORIZO = (1, 32, 16, 16, 16)
POS_ONION = (1, 0, 16, 16, 16)
POS_TOMATO = (1, 0, 0, 16, 16)
POS_EGGS = (1, 32, 0, 16, 16)
POS_POTATO = (1, 64, 0, 16, 16)

POS_CHOP_TOMATO = (1, 16, 0, 16, 16)
POS_CHOP_ONION = (1, 16, 16, 16, 16)
POS_CHOP_POTATO = (1, 64, 16, 16, 16)
POS_CHOP_CHORIZO = (1, 48, 16, 16, 16)

# Upper-chef sprites
UPPER_CHEF_EMPTY_HANDS_BACK = (0, 0, 16, 16, 16)
UPPER_CHEF_EMPTY_HANDS_FRONT = (0, 0, 0, 16, 16)
UPPER_CHEF_EMPTY_DISH_BACK = (0, 32, 16, 16, 16)
UPPER_CHEF_EMPTY_DISH_FRONT = (0, 32, 0, 16, 16)
UPPER_CHEF_GAZPACHO_BACK = (0, 64, 16, 16, 16)
UPPER_CHEF_GAZPACHO_FRONT = (0, 32, 32, 16, 16)
UPPER_CHEF_TORTILLA_BACK = (0, 64, 16, 16, 16)
UPPER_CHEF_TORTILLA_FRONT = (0, 128, 32, 16, 16)
UPPER_CHEF_EGGS_CHORIZO_BACK = (0, 64, 16, 16, 16)
UPPER_CHEF_EGGS_CHORIZO_FRONT = (0, 192, 32, 16, 16)

# Lower-chef sprites
LOWER_CHEF_EMPTY_HANDS_BACK = (0, 16, 16, 16, 16)
LOWER_CHEF_EMPTY_HANDS_FRONT = (0, 16, 0, 16, 16)
LOWER_CHEF_EMPTY_DISH_BACK = (0, 48, 16, 16, 16)
LOWER_CHEF_EMPTY_DISH_FRONT = (0, 48, 0, 16, 16)
LOWER_CHEF_GAZPACHO_BACK = (0, 80, 16, 16, 16)
LOWER_CHEF_GAZPACHO_FRONT = (0, 32, 48, 16, 16)
LOWER_CHEF_TORTILLA_BACK = (0, 80, 16, 16, 16)
LOWER_CHEF_TORTILLA_FRONT = (0, 128, 48, 16, 16)
LOWER_CHEF_EGGS_CHORIZO_BACK = (0, 80, 16, 16, 16)
LOWER_CHEF_EGGS_CHORIZO_FRONT = (0, 192, 48, 16, 16)

# Ingredient sprites shown in a chef's hand
UPPER_CHEF_INGREDIENT_SPRITES = {
    "tomato": {
        "up": (0, 32, 16, 16, 16),
        "down": (0, 0, 32, 16, 16),
    },
    "tomato_chopped": {
        "up": (0, 32, 16, 16, 16),
        "down": (0, 16, 32, 16, 16),
    },
    "potato": {
        "up": (0, 32, 16, 16, 16),
        "down": (0, 96, 32, 16, 16),
    },
    "potato_chopped": {
        "up": (0, 32, 16, 16, 16),
        "down": (0, 112, 32, 16, 16),
    },
    "onion": {
        "up": (0, 32, 16, 16, 16),
        "down": (0, 144, 16, 16, 16),
    },
    "onion_chopped": {
        "up": (0, 32, 16, 16, 16),
        "down": (0, 144, 32, 16, 16),
    },
    "chorizo": {
        "up": (0, 32, 16, 16, 16),
        "down": (0, 160, 32, 16, 16),
    },
    "chorizo_chopped": {
        "up": (0, 32, 16, 16, 16),
        "down": (0, 176, 32, 16, 16),
    },
    "eggs": {
        "up": (0, 32, 16, 16, 16),
        "down": (0, 48, 32, 16, 16),
    },
}

LOWER_CHEF_INGREDIENT_SPRITES = {
    "tomato": {
        "up": (0, 48, 16, 16, 16),
        "down": (0, 0, 48, 16, 16),
    },
    "tomato_chopped": {
        "up": (0, 48, 16, 16, 16),
        "down": (0, 16, 48, 16, 16),
    },
    "potato": {
        "up": (0, 48, 16, 16, 16),
        "down": (0, 96, 48, 16, 16),
    },
    "potato_chopped": {
        "up": (0, 48, 16, 16, 16),
        "down": (0, 112, 48, 16, 16),
    },
    "onion": {
        "up": (0, 48, 16, 16, 16),
        "down": (0, 144, 64, 16, 16),
    },
    "onion_chopped": {
        "up": (0, 48, 16, 16, 16),
        "down": (0, 144, 48, 16, 16),
    },
    "chorizo": {
        "up": (0, 48, 16, 16, 16),
        "down": (0, 160, 48, 16, 16),
    },
    "chorizo_chopped": {
        "up": (0, 48, 16, 16, 16),
        "down": (0, 176, 48, 16, 16),
    },
    "eggs": {
        "up": (0, 48, 16, 16, 16),
        "down": (0, 48, 48, 16, 16),
    },
}

CHEF_SPRITES = {
    "upper": {
        ("empty", "up"): UPPER_CHEF_EMPTY_HANDS_BACK,
        ("empty", "down"): UPPER_CHEF_EMPTY_HANDS_FRONT,
        ("dish", "up"): UPPER_CHEF_EMPTY_DISH_BACK,
        ("dish", "down"): UPPER_CHEF_EMPTY_DISH_FRONT,
        ("gazpacho", "up"): UPPER_CHEF_GAZPACHO_BACK,
        ("gazpacho", "down"): UPPER_CHEF_GAZPACHO_FRONT,
        ("tortilla", "up"): UPPER_CHEF_TORTILLA_BACK,
        ("tortilla", "down"): UPPER_CHEF_TORTILLA_FRONT,
        ("eggs_chorizo", "up"): UPPER_CHEF_EGGS_CHORIZO_BACK,
        ("eggs_chorizo", "down"): UPPER_CHEF_EGGS_CHORIZO_FRONT,
    },
    "lower": {
        ("empty", "up"): LOWER_CHEF_EMPTY_HANDS_BACK,
        ("empty", "down"): LOWER_CHEF_EMPTY_HANDS_FRONT,
        ("dish", "up"): LOWER_CHEF_EMPTY_DISH_BACK,
        ("dish", "down"): LOWER_CHEF_EMPTY_DISH_FRONT,
        ("gazpacho", "up"): LOWER_CHEF_GAZPACHO_BACK,
        ("gazpacho", "down"): LOWER_CHEF_GAZPACHO_FRONT,
        ("tortilla", "up"): LOWER_CHEF_TORTILLA_BACK,
        ("tortilla", "down"): LOWER_CHEF_TORTILLA_FRONT,
        ("eggs_chorizo", "up"): LOWER_CHEF_EGGS_CHORIZO_BACK,
        ("eggs_chorizo", "down"): LOWER_CHEF_EGGS_CHORIZO_FRONT,
    },
}

INGREDIENT_SPRITES = {
    "upper": UPPER_CHEF_INGREDIENT_SPRITES,
    "lower": LOWER_CHEF_INGREDIENT_SPRITES,
}

INGREDIENT_IMAGES = {
    "chorizo": POS_CHORIZO,
    "potato": POS_POTATO,
    "onion": POS_ONION,
    "tomato": POS_TOMATO,
    "eggs": POS_EGGS,
}

CHOPPED_INGREDIENT_IMAGES = {
    "tomato": POS_CHOP_TOMATO,
    "onion": POS_CHOP_ONION,
    "potato": POS_CHOP_POTATO,
    "chorizo": POS_CHOP_CHORIZO,
}

PREPARED_DISH_IMAGES = {
    "gazpacho": (1, 0, 48, 16, 16),
    "tortilla": (1, 16, 48, 16, 16),
    "eggs_chorizo": (1, 32, 48, 16, 16),
}

# Station entries: (column, row, type, item)
STATION_LAYOUT = (
    (0, 0, "drawer", "onion"),
    (1, 0, "drawer", "eggs"),
    (2, 0, "drawer", "chorizo"),
    (3, 0, "free_worktop", None),
    (4, 0, "chopping_board", None),
    (5, 0, "free_worktop", None),
    (6, 0, "blender", None),
    (7, 0, "free_worktop", None),
    (11, 0, "delivery", None),
    (0, 8, "drawer", "tomato"),
    (1, 8, "drawer", "potato"),
    (2, 8, "free_worktop", None),
    (3, 8, "free_worktop", None),
    (5, 8, "chopping_board", None),
    (6, 8, "free_worktop", None),
    (7, 8, "pan", None),
    (9, 8, "plates", None),
    (5, 4, "bin", None),
    (1, 4, "pass", None),
    (3, 4, "pass", None),
    (7, 4, "pass", None),
    (10, 4, "pass", None),
)

INGREDIENT_NAMES = (
    "chorizo",
    "potato",
    "onion",
    "tomato",
    "eggs",
)

RECIPE_NAMES = (
    "gazpacho",
    "tortilla",
    "eggs_chorizo",
)

RECIPE_DATA = {
    "gazpacho": {
        "points": 10,
        "penalty": 5,
        "time_limit": 48 * FPS,
        "order_sprite": (0, 32, 32, 16, 16),
        "order_ingredients": ("Tomato", "Onion"),
    },
    "tortilla": {
        "points": 12,
        "penalty": 6,
        "time_limit": 60 * FPS,
        "order_sprite": (0, 128, 48, 16, 16),
        "order_ingredients": ("Eggs", "Potato", "Onion"),
    },
    "eggs_chorizo": {
        "points": 12,
        "penalty": 6,
        "time_limit": 60 * FPS,
        "order_sprite": (0, 192, 48, 16, 16),
        "order_ingredients": ("Eggs", "Chorizo", "Potato"),
    },
}

# HUD layout
HUD_SCORE_X = 145
HUD_SCORE_Y = 1
HUD_FAILURES_X = 145
HUD_FAILURES_Y = 9
HUD_TIME_X = 145
HUD_TIME_Y = 17
HUD_LEVEL_X = 2
HUD_LEVEL_Y = 1
HUD_TEXT_COLOR = 7

ORDER_START_X = 2
ORDER_Y = 8
ORDER_SPACING = 62
ORDER_TIMER_OFFSET_Y = 17
ORDER_ICON_OFFSET_X = 18
ORDER_ICON_SPACING = 16

# Game-over panel
GAME_OVER_RECT_X = 45
GAME_OVER_RECT_Y = 72
GAME_OVER_RECT_WIDTH = 102
GAME_OVER_RECT_HEIGHT = 32
GAME_OVER_RECT_COLOR = 0
GAME_OVER_TITLE_X = 71
GAME_OVER_TITLE_Y = 84
GAME_OVER_SCORE_X = 67
GAME_OVER_SCORE_Y = 94

# Input keys
CHEF1_LEFT_KEY = pyxel.KEY_A
CHEF1_RIGHT_KEY = pyxel.KEY_D
CHEF1_UP_KEY = pyxel.KEY_W
CHEF1_DOWN_KEY = pyxel.KEY_S
CHEF1_ACTION_KEY = pyxel.KEY_LSHIFT

CHEF2_LEFT_KEY = pyxel.KEY_LEFT
CHEF2_RIGHT_KEY = pyxel.KEY_RIGHT
CHEF2_UP_KEY = pyxel.KEY_UP
CHEF2_DOWN_KEY = pyxel.KEY_DOWN
CHEF2_ACTION_KEY = pyxel.KEY_RSHIFT
QUIT_KEY = pyxel.KEY_Q