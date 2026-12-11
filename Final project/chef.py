from chef_actions import ChefActions
from constants import (
    CHEF_SPRITE_SIZE,
    UPPER_CHEF_Y_LIMITS,
    LOWER_CHEF_Y_LIMITS,
    UPPER_CHEF_EMPTY_HANDS_BACK,
    UPPER_CHEF_EMPTY_HANDS_FRONT,
    UPPER_CHEF_EMPTY_DISH_BACK,
    UPPER_CHEF_EMPTY_DISH_FRONT,
    UPPER_CHEF_GAZPACHO_BACK,
    UPPER_CHEF_GAZPACHO_FRONT,
    UPPER_CHEF_TORTILLA_BACK,
    UPPER_CHEF_TORTILLA_FRONT,
    UPPER_CHEF_EGGS_CHORIZO_BACK,
    UPPER_CHEF_EGGS_CHORIZO_FRONT,
    LOWER_CHEF_EMPTY_HANDS_BACK,
    LOWER_CHEF_EMPTY_HANDS_FRONT,
    LOWER_CHEF_EMPTY_DISH_BACK,
    LOWER_CHEF_EMPTY_DISH_FRONT,
    LOWER_CHEF_GAZPACHO_BACK,
    LOWER_CHEF_GAZPACHO_FRONT,
    LOWER_CHEF_TORTILLA_BACK,
    LOWER_CHEF_TORTILLA_FRONT,
    LOWER_CHEF_EGGS_CHORIZO_BACK,
    LOWER_CHEF_EGGS_CHORIZO_FRONT,
    UPPER_CHEF_INGREDIENT_SPRITES,
    LOWER_CHEF_INGREDIENT_SPRITES,
)


class Chef:
    TILE_SIZE = CHEF_SPRITE_SIZE
    BOARD_TOP_Y = 32
    SPRITE_SIZE = CHEF_SPRITE_SIZE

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

    def __init__(self, x: int, y: int, pos: str, hand=None):
        pos = pos.lower()

        if pos not in ("upper", "lower"):
            raise ValueError("Position must be 'upper' or 'lower'")

        self.x = x
        self.y = y
        self._position = pos
        self._hand = hand
        self._direction = "down"

        self.clamp_position()

    @property
    def hand(self):
        return self._hand

    @hand.setter
    def hand(self, hand):
        self._hand = hand

    @property
    def image(self):
        state = self.visual_state()
        direction = "up" if self._direction == "up" else "down"

        ingredient_sprites = self.INGREDIENT_SPRITES[self._position]
        ingredient_image = ingredient_sprites.get(state, {}).get(direction)

        if ingredient_image is not None:
            return ingredient_image

        sprites = self.CHEF_SPRITES[self._position]

        if (state, direction) in sprites:
            return sprites[(state, direction)]

        if state != "empty":
            return sprites[("dish", direction)]

        return sprites[("empty", direction)]

    def facing_cell(self):
        center_x = self.x + self.TILE_SIZE // 2
        center_y = self.y + self.TILE_SIZE // 2
        col = center_x // self.TILE_SIZE
        row = (center_y - self.BOARD_TOP_Y) // self.TILE_SIZE

        if self._direction == "left":
            col -= 1
        elif self._direction == "right":
            col += 1
        elif self._direction == "up":
            row -= 1
        elif self._direction == "down":
            row += 1

        return col, row

    def clamp_position(self, board_width=None):
        if board_width is not None:
            max_x = board_width - self.SPRITE_SIZE
            self.x = max(0, min(max_x, self.x))

        if self._position == "upper":
            min_y, max_y = UPPER_CHEF_Y_LIMITS
        else:
            min_y, max_y = LOWER_CHEF_Y_LIMITS

        self.y = max(min_y, min(max_y, self.y))

    def move(self, direction: str, board):
        direction = direction.lower()
        if direction not in ("left", "right", "up", "down"):
            raise ValueError("Invalid direction")

        self._direction = direction

        min_y, max_y = (
            UPPER_CHEF_Y_LIMITS
            if self._position == "upper"
            else LOWER_CHEF_Y_LIMITS
        )

        next_x = self.x
        next_y = self.y

        if direction == "left":
            next_x -= 1
        elif direction == "right":
            next_x += 1
        elif direction == "up":
            next_y -= 1
        else:
            next_y += 1

        # Keep the chef within the board and its assigned vertical lane.
        next_x = max(0, min(board.width - self.SPRITE_SIZE, next_x))
        next_y = max(min_y, min(max_y, next_y))

        # Reject the move if any part of the chef would overlap a counter row.
        from constants import BLOCKED_CHEF_ROWS

        sprite_left = next_x
        sprite_right = next_x + self.SPRITE_SIZE
        sprite_top = next_y
        sprite_bottom = next_y + self.SPRITE_SIZE

        for row in BLOCKED_CHEF_ROWS:
            counter_top = self.BOARD_TOP_Y + row * self.TILE_SIZE
            counter_bottom = counter_top + self.TILE_SIZE

            overlaps_vertically = (
                    sprite_top < counter_bottom
                    and sprite_bottom > counter_top
            )
            if not overlaps_vertically:
                continue

            # These rows are blocked across the board's full width.
            if sprite_left < board.width and sprite_right > 0:
                return

        self.x = next_x
        self.y = next_y

    def visual_state(self):
        if not isinstance(self._hand, dict):
            return "empty"

        if self._hand.get("type") != "dish":
            return "empty"

        prepared = self._hand.get("prepared")

        if prepared in ("gazpacho", "tortilla", "eggs_chorizo"):
            return prepared

        ingredients = self._hand.get("ingredients", [])

        if not ingredients:
            return "dish"

        if len(ingredients) != 1:
            return "dish"

        item = ingredients[0]

        if isinstance(item, dict):
            name = item.get("name", "").lower()
            chopped = item.get("chopped", False)
            cooked = item.get("cooked", False)
        else:
            name = str(item).lower()
            chopped = name.startswith("chopped ")
            cooked = name.startswith("cooked ")

            if chopped:
                name = name.removeprefix("chopped ")
            elif cooked:
                name = name.removeprefix("cooked ")

        if name in ("egg", "eggs"):
            name = "eggs"

        if name == "gazpacho":
            return "gazpacho"

        if name not in (
            "tomato",
            "potato",
            "onion",
            "chorizo",
            "eggs",
        ):
            return "dish"

        if cooked:
            return name + "_cooked"

        if chopped:
            return name + "_chopped"

        return name

    def act(self, board):
        ChefActions.act(self, board)