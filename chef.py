from constants import (
    BLOCKED_CHEF_ROWS,
    BOARD_TOP_Y,
    CHEF_SPRITE_SIZE,
    CHEF_SPRITES,
    INGREDIENT_SPRITES,
    LOWER_CHEF_Y_LIMITS,
    TILE_SIZE,
    UPPER_CHEF_Y_LIMITS,
)


class Chef:
    """
    Represents a chef in the kitchen.

    A chef can move within its assigned area of the kitchen,
    carry dishes, interact with stations and display different
    sprites depending on its current state.
    """

    # Class constants used for movement and position calculations
    TILE_SIZE = TILE_SIZE
    BOARD_TOP_Y = BOARD_TOP_Y
    SPRITE_SIZE = CHEF_SPRITE_SIZE

    def __init__(self, x: int, y: int, pos: str, hand=None):
        """
        Creates a chef.

        :param x: Initial horizontal position.
        :param y: Initial vertical position.
        :param pos: Assigned kitchen area ("upper" or "lower").
        :param hand: Object currently carried by the chef.
        """

        position = pos.lower()

        if position not in ("upper", "lower"):
            raise ValueError("Position must be 'upper' or 'lower'")

        self.x = x
        self.y = y

        self._position = position
        self._hand = hand

        # Initial facing direction
        self._direction = "down"

        # Ensure the chef starts within valid limits
        self.clamp_position()

    @property
    def hand(self):
        """
        Returns the object currently carried by the chef.
        """
        return self._hand

    @hand.setter
    def hand(self, value):
        """
        Updates the object carried by the chef.
        """
        self._hand = value

    @property
    def image(self):
        """
        Returns the sprite associated with the current
        visual state of the chef.

        The sprite depends on:
        - kitchen area (upper or lower)
        - direction being faced
        - object currently carried
        """

        state = self.visual_state()

        # Only front and back sprites are used
        direction = "up" if self._direction == "up" else "down"

        # Check if there is a special sprite for the ingredient
        ingredient_image = (
            INGREDIENT_SPRITES[self._position]
            .get(state, {})
            .get(direction)
        )

        if ingredient_image is not None:
            return ingredient_image

        sprites = CHEF_SPRITES[self._position]

        # Default sprite if no ingredient-specific image exists
        fallback_state = "dish" if state != "empty" else "empty"

        return sprites.get(
            (state, direction),
            sprites[(fallback_state, direction)],
        )

    def facing_cell(self):
        """
        Determines the board cell directly in front of the chef.

        Returns:
            tuple[int, int]: (column, row)
        """

        center_x = self.x + self.TILE_SIZE // 2
        center_y = self.y + self.TILE_SIZE // 2

        col = center_x // self.TILE_SIZE
        row = (center_y - self.BOARD_TOP_Y) // self.TILE_SIZE

        # Offset the cell according to the direction faced
        if self._direction == "left":
            col -= 1

        elif self._direction == "right":
            col += 1

        elif self._direction == "up":
            row -= 1

        else:
            row += 1

        return col, row

    def clamp_position(self, board_width=None):
        """
        Restricts the chef to valid positions inside
        the kitchen area assigned to it.
        """

        if board_width is not None:

            max_x = board_width - self.SPRITE_SIZE

            self.x = max(0, min(max_x, self.x))

        limits = (
            UPPER_CHEF_Y_LIMITS
            if self._position == "upper"
            else LOWER_CHEF_Y_LIMITS
        )

        min_y, max_y = limits

        self.y = max(min_y, min(max_y, self.y))

    def move(self, direction: str, board):
        """
        Moves the chef one pixel in the specified direction.

        Movement is restricted by:
        - screen boundaries
        - assigned kitchen area
        - blocked counter rows
        """

        direction = direction.lower()

        if direction not in ("left", "right", "up", "down"):
            raise ValueError("Invalid direction")

        self._direction = direction

        limits = (
            UPPER_CHEF_Y_LIMITS
            if self._position == "upper"
            else LOWER_CHEF_Y_LIMITS
        )

        min_y, max_y = limits

        next_x, next_y = self.x, self.y

        if direction == "left":
            next_x -= 1

        elif direction == "right":
            next_x += 1

        elif direction == "up":
            next_y -= 1

        else:
            next_y += 1

        # Keep inside screen limits
        next_x = max(
            0,
            min(board.width - self.SPRITE_SIZE, next_x)
        )

        next_y = max(min_y, min(max_y, next_y))

        sprite_top = next_y
        sprite_bottom = next_y + self.SPRITE_SIZE

        # Prevent crossing blocked counter rows
        for blocked_row in BLOCKED_CHEF_ROWS:

            counter_top = (
                self.BOARD_TOP_Y
                + blocked_row * self.TILE_SIZE
            )

            counter_bottom = counter_top + self.TILE_SIZE

            if (
                sprite_top < counter_bottom
                and sprite_bottom > counter_top
            ):
                return

        self.x = next_x
        self.y = next_y

    def visual_state(self):
        """
        Determines which visual state should be displayed.

        Possible states:
        - empty
        - dish
        - tomato
        - tomato_chopped
        - onion
        - onion_chopped
        - potato
        - potato_chopped
        - chorizo
        - chorizo_chopped
        - eggs
        - eggs_cooked
        - gazpacho
        - tortilla
        - eggs_chorizo
        """

        # Chef is not carrying a valid dish
        if not isinstance(self._hand, dict):
            return "empty"

        if self._hand.get("type") != "dish":
            return "empty"

        # Completed recipes have priority
        prepared = self._hand.get("prepared")

        if prepared in (
            "gazpacho",
            "tortilla",
            "eggs_chorizo",
        ):
            return prepared

        ingredients = self._hand.get("ingredients", [])

        # Generic dish if there are multiple ingredients
        if not isinstance(ingredients, list) or len(ingredients) != 1:
            return "dish"

        item = ingredients[0]

        # Read ingredient information
        if isinstance(item, dict):

            name = str(
                item.get("name", "")
            ).strip().lower()

            chopped = bool(
                item.get("chopped", False)
            )

            cooked = bool(
                item.get("cooked", False)
            )

        else:

            name = str(item).strip().lower()

            chopped = name.startswith(
                "chopped "
            )

            cooked = name.startswith(
                "cooked "
            )

            if chopped:
                name = name.removeprefix("chopped ")

            if cooked:
                name = name.removeprefix("cooked ")

        # Standardize ingredient naming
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

        # Ingredient modifiers
        if cooked:
            return name + "_cooked"

        if chopped:
            return name + "_chopped"

        return name

    def act(self, board):
        """
        Executes the action corresponding to the station
        currently being faced by the chef.
        """

        from chef_actions import ChefActions

        ChefActions.act(self, board)