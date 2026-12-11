CHEF_SPRITE_SIZE = 16
UPPER_CHEF_Y_LIMITS = (48, 96)
LOWER_CHEF_Y_LIMITS = (112, 160)
BLOCKED_CHEF_ROWS = frozenset({0, 4, 8})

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

# Replace None with the exact 16x16 sprite tuples for each ingredient.
UPPER_CHEF_INGREDIENT_SPRITES = {
    "tomato": {"up": (0,32,16,16,16), "down": (0,0,32,16,16)},
    "tomato_chopped": {"up": (0,32,16,16,16), "down": (0,16,32,16,16)},
    "potato": {"up":(0,32,16,16,16), "down": (0,96,32,16,16)},
    "potato_chopped": {"up": (0,32,16,16,16), "down": (0,112,32,16,16)},
    "onion": {"up": (0,32,16,16,16), "down": (0,144,16,16,16)},
    "onion_chopped": {"up":(0,32,16,16,16), "down": (0,144,32,16,16)},
    "chorizo": {"up": (0,32,16,16,16), "down": (0,160,32,16,16)},
    "chorizo_chopped": {"up": (0,32,16,16,16), "down": (0,176,32,16,16)},
    "eggs": {"up": (0,32,16,16,16), "down": (0,48,32,16,16)},
}

LOWER_CHEF_INGREDIENT_SPRITES = {
    "tomato": {"up": (0, 48, 16, 16, 16), "down": (0,0,48,16,16)},
    "tomato_chopped": {"up": (0, 48, 16, 16, 16), "down": (0, 16, 48, 16, 16)},
    "potato": {"up": (0, 48, 16, 16, 16), "down": (0,96,48,16,16)},
    "potato_chopped": {"up": (0, 48, 16, 16, 16),"down": (0, 112, 48, 16, 16)},
    "onion": {"up": (0, 48, 16, 16, 16), "down":(0,144,64,16,16)},
    "onion_chopped": {"up": (0, 48, 16, 16, 16), "down": (0, 144, 48, 16, 16)},
    "chorizo": {"up": (0, 48, 16, 16, 16), "down": (0,160,48,16,16)},
    "chorizo_chopped": {"up": (0, 48, 16, 16, 16),"down": (0, 176, 48, 16, 16)},
    "eggs": {"up": (0, 48, 16, 16, 16), "down": (0,48,48,16,16)},
}