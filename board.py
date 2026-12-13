"""
We create the Board class, which controls
the whole game. It manages chefs, stations, orders,
scores, levels and all drawing and update operations.
"""

import random
from typing import Any

import pyxel

from chef import Chef

# Game constants
from constants import (
    BACKGROUND_IMAGE_BANK,
    BOARD_HEIGHT,
    BOARD_TOP_Y,
    BOARD_WIDTH,
    CHOPPED_INGREDIENT_IMAGES,
    CHEF1_ACTION_KEY,
    CHEF1_DOWN_KEY,
    CHEF1_LEFT_KEY,
    CHEF1_RIGHT_KEY,
    CHEF1_UP_KEY,
    CHEF2_ACTION_KEY,
    CHEF2_DOWN_KEY,
    CHEF2_LEFT_KEY,
    CHEF2_RIGHT_KEY,
    CHEF2_UP_KEY,
    FIRST_ORDER_FRAMES,
    FPS,
    GAME_OVER_RECT_COLOR,
    GAME_OVER_RECT_HEIGHT,
    GAME_OVER_RECT_WIDTH,
    GAME_OVER_RECT_X,
    GAME_OVER_RECT_Y,
    GAME_OVER_SCORE_X,
    GAME_OVER_SCORE_Y,
    GAME_OVER_TITLE_X,
    GAME_OVER_TITLE_Y,
    HUD_FAILURES_X,
    HUD_FAILURES_Y,
    HUD_LEVEL_X,
    HUD_LEVEL_Y,
    HUD_SCORE_X,
    HUD_SCORE_Y,
    HUD_TEXT_COLOR,
    HUD_TIME_X,
    HUD_TIME_Y,
    INGREDIENT_IMAGES,
    INGREDIENT_NAMES,
    MAX_FAILURES,
    MAX_VISIBLE_ORDERS,
    MAX_WAITING_ORDERS,
    ORDER_ICON_OFFSET_X,
    ORDER_ICON_SPACING,
    ORDER_SPACING,
    ORDER_START_X,
    ORDER_TIMER_OFFSET_Y,
    ORDER_Y,
    POS_PLATE,
    PREPARED_DISH_IMAGES,
    QUIT_KEY,
    RECIPE_DATA,
    RECIPE_NAMES,
    SERVICE_FRAMES,
    STATION_LAYOUT,
    TILE_SIZE,
    TRANSPARENT_COLOR,
)

from ingredients import Ingredient


# Sprite used for an empty plate
EMPTY_PLATE_IMAGE = POS_PLATE


class Board:
    """
    Main game controller.

    The Board class is responsible for:
    - creating chefs and stations
    - generating customer orders
    - managing score and levels
    - processing game updates
    - drawing the game interface
    """

    def __init__(self):
        """
        Initializes the game board and starts Pyxel.
        """

        # Board dimensions
        self.width = BOARD_WIDTH
        self.height = BOARD_HEIGHT

        # Create both chefs
        self.chef1 = Chef(96, 64, "upper")
        self.chef2 = Chef(96, 128, "lower")

        # Create all stations defined in the layout
        self.stations: dict[tuple[int, int], dict[str, Any]] = {}

        for station_col, station_row, station_type, item_name in STATION_LAYOUT:

            station: dict[str, Any] = {
                "type": station_type
            }

            # Drawers contain ingredients
            if station_type == "drawer":
                station["item"] = item_name

            # Processing stations store temporary contents
            elif station_type in ("blender", "pan"):
                station["content"] = []

            # Utility stations do not store dishes
            elif station_type in (
                "chopping_board",
                "bin",
                "delivery"
            ):
                station["content"] = None

            # Worktops and transfer stations may contain dishes
            else:
                station["dish"] = None

            self.stations[(station_col, station_row)] = station

        # Create reusable ingredient objects
        self.ingredients = [
            Ingredient(name)
            for name in INGREDIENT_NAMES
        ]

        # Game progression variables
        self.level = 1
        self.score = 0
        self.failures = 0

        # Service timer variables
        self.frames_elapsed = 0
        self.service_frames_left = SERVICE_FRAMES

        # Active customer orders
        self.pending_orders: list[dict[str, Any]] = []

        self.next_order_frame = FIRST_ORDER_FRAMES
        self.orders_spawned = 0
        self.orders_this_level = 4

        self.order_spacing = (
            SERVICE_FRAMES - FIRST_ORDER_FRAMES
        ) // 3

        self.game_over = False

        # Recipe generation cycle
        self._order_cycle: list[str] = []
        self.reset_order_cycle()

        # Initialize and start Pyxel
        pyxel.init(
            self.width,
            self.height,
            title="Service Rush",
            display_scale=4,
        )

        pyxel.load("game1.pyxres")
        pyxel.playm(0, loop=True)

        pyxel.run(
            self.update,
            self.draw
        )

    def reset_stations(self):
        """
        Resets all kitchen stations to their default state.

        Removes dishes from worktops and clears the
        contents of processing stations.
        """
        for station in self.stations.values():
            if station.get("type") == "drawer":
                continue

            if station.get("type") in ("blender", "pan"):
                station["content"] = []
            elif station.get("type") in ("chopping_board", "bin", "delivery"):
                station["content"] = None
            else:
                station["dish"] = None

    def start_level(self):
        """
        Starts a new level and resets the kitchen state.
        """
        self.level += 1
        self.frames_elapsed = 0
        self.service_frames_left = SERVICE_FRAMES
        self.pending_orders.clear()
        self.next_order_frame = FIRST_ORDER_FRAMES
        self.orders_spawned = 0
        self.orders_this_level = self.level + 3
        self.order_spacing = (
            SERVICE_FRAMES - FIRST_ORDER_FRAMES
        ) // max(1, self.orders_this_level - 1)

        self.chef1.hand = None
        self.chef2.hand = None
        self.chef1.x, self.chef1.y = 96, 64
        self.chef2.x, self.chef2.y = 96, 128
        self.chef1.clamp_position(self.width)
        self.chef2.clamp_position(self.width)

        self.reset_stations()
        self.reset_order_cycle()

    def reset_order_cycle(self):
        """
        Creates a shuffled cycle of recipes.

        Every recipe will appear once before the cycle
        is regenerated.
        """
        self._order_cycle = list(RECIPE_NAMES)
        random.shuffle(self._order_cycle)

    def spawn_order(self):
        """
        Creates a new customer order.
        """
        if not self._order_cycle:
            self.reset_order_cycle()

        recipe_name = self._order_cycle.pop(0)
        self.pending_orders.append({
            "recipe": recipe_name,
            "frames_left": RECIPE_DATA[recipe_name]["time_limit"],
        })
        self.orders_spawned += 1

    def lose_order(self, order: dict[str, Any]):
        """
        Applies score penalties and increases the
        failure counter.
        """
        if order not in self.pending_orders:
            return

        recipe_name = order.get("recipe")
        if not isinstance(recipe_name, str):
            return

        recipe_data = RECIPE_DATA.get(recipe_name)
        if recipe_data is None:
            self.pending_orders.remove(order)
            return

        self.pending_orders.remove(order)
        self.score = max(0, self.score - recipe_data["penalty"])
        self.failures += 1
        pyxel.play(3, 5)

    def deliver(self, dish: dict[str, Any] | None):
        """
        Validates and processes a delivered dish.
        """
        if dish is None:
            self.failures += 1
            pyxel.play(3, 5)
            return

        prepared = dish.get("prepared")
        if not isinstance(prepared, str):
            self.failures += 1
            pyxel.play(3, 5)
            return

        for order in self.pending_orders[:]:
            if order.get("recipe") == prepared:
                self.pending_orders.remove(order)
                self.score += RECIPE_DATA[prepared]["points"]
                pyxel.play(3, 4)
                return

        self.failures += 1
        pyxel.play(3, 5)

    def update_game_state(self):
        """
        Updates service timers, active orders,
        level progression and game-over conditions.
        """
        if self.game_over:
            return

        self.frames_elapsed += 1
        self.service_frames_left -= 1

        if (
            self.orders_spawned < self.orders_this_level
            and self.frames_elapsed >= self.next_order_frame
            and len(self.pending_orders) < MAX_WAITING_ORDERS
        ):
            self.spawn_order()
            self.next_order_frame += self.order_spacing

        for order in self.pending_orders[:]:
            frames_left = order.get("frames_left")
            if not isinstance(frames_left, int):
                continue

            frames_left -= 1
            order["frames_left"] = frames_left

            if frames_left <= 0:
                self.lose_order(order)

        if self.failures >= MAX_FAILURES:
            self.game_over = True
            pyxel.stop()
            return

        if self.service_frames_left <= 0:
            self.start_level()

    def update(self):
        """
        Processes keyboard input and updates the game.
        """
        if pyxel.btnp(QUIT_KEY):
            pyxel.quit()

        self.update_game_state()

        if self.game_over:
            return

        if pyxel.btn(CHEF1_LEFT_KEY):
            self.chef1.move("left", self)
        if pyxel.btn(CHEF1_RIGHT_KEY):
            self.chef1.move("right", self)
        if pyxel.btn(CHEF1_UP_KEY):
            self.chef1.move("up", self)
        if pyxel.btn(CHEF1_DOWN_KEY):
            self.chef1.move("down", self)
        if pyxel.btnp(CHEF1_ACTION_KEY):
            self.chef1.act(self)

        if pyxel.btn(CHEF2_LEFT_KEY):
            self.chef2.move("left", self)
        if pyxel.btn(CHEF2_RIGHT_KEY):
            self.chef2.move("right", self)
        if pyxel.btn(CHEF2_UP_KEY):
            self.chef2.move("up", self)
        if pyxel.btn(CHEF2_DOWN_KEY):
            self.chef2.move("down", self)
        if pyxel.btnp(CHEF2_ACTION_KEY):
            self.chef2.act(self)

    def find_ingredient(self, name: str | None) -> Ingredient | None:
        """
        Searches for an ingredient
        """
        if not isinstance(name, str):
            return None

        normalized_name = name.strip().lower()
        if normalized_name in ("egg", "eggs"):
            normalized_name = "eggs"

        for ingredient in self.ingredients:
            if ingredient.name.lower() == normalized_name:
                return ingredient

        return None

    def draw_drawer_ingredients(self):
        """
        Draws the ingredient icons stored inside
        ingredient drawers.
        """
        for (station_col, station_row), station in self.stations.items():
            if station.get("type") != "drawer":
                continue

            item_name = station.get("item")
            if not isinstance(item_name, str):
                continue

            image = INGREDIENT_IMAGES.get(item_name)
            if image is None:
                continue

            px = station_col * TILE_SIZE
            py = BOARD_TOP_Y + station_row * TILE_SIZE

            pyxel.blt(
                px,
                py,
                *image,
                colkey=TRANSPARENT_COLOR,
            )

    def draw_station_dishes(self):
        """
        Draws every dish currently placed on a station,
        including ingredients and prepared recipes.
        """
        for (station_col, station_row), station in self.stations.items():
            dish = station.get("dish")
            if not isinstance(dish, dict):
                continue

            dish_x = station_col * TILE_SIZE
            dish_y = BOARD_TOP_Y + station_row * TILE_SIZE
            prepared_name = dish.get("prepared")

            if isinstance(prepared_name, str):
                prepared_sprite = PREPARED_DISH_IMAGES.get(prepared_name)
                if prepared_sprite is not None:
                    pyxel.blt(
                        dish_x,
                        dish_y,
                        *prepared_sprite,
                        colkey=TRANSPARENT_COLOR,
                    )
                continue

            contents = dish.get("ingredients")
            if not isinstance(contents, list) or not contents:
                pyxel.blt(
                    dish_x,
                    dish_y,
                    *EMPTY_PLATE_IMAGE,
                    colkey=0,
                )
                continue

            first_content = contents[0]
            name = ""
            chopped = False

            if isinstance(first_content, dict):
                raw_name = first_content.get("name")
                if not isinstance(raw_name, str):
                    continue

                name = raw_name.strip().lower()
                chopped = bool(first_content.get("chopped", False))
            elif isinstance(first_content, str):
                name = first_content.strip().lower()
                chopped = name.startswith("chopped ")
                name = name.removeprefix("chopped ")

            name = name.removeprefix("cooked ")

            if name in ("egg", "eggs"):
                name = "eggs"

            ingredient_sprite = None
            if chopped:
                ingredient_sprite = CHOPPED_INGREDIENT_IMAGES.get(name)

            if ingredient_sprite is None:
                ingredient_sprite = INGREDIENT_IMAGES.get(name)

            if not isinstance(ingredient_sprite, tuple):
                continue

            pyxel.blt(
                dish_x,
                dish_y,
                *ingredient_sprite,
                colkey=TRANSPARENT_COLOR,
            )

    def draw_order(self, order: dict[str, Any], x: int, y: int):
        """
        Draws a customer order together with its
        ingredients and remaining time.
        """
        recipe_name = order.get("recipe")
        if not isinstance(recipe_name, str):
            return

        recipe_data = RECIPE_DATA.get(recipe_name)
        if recipe_data is None:
            return

        pyxel.blt(
            x,
            y,
            *recipe_data["order_sprite"],
            colkey=TRANSPARENT_COLOR,
        )

        icon_x = x + ORDER_ICON_OFFSET_X
        for ingredient_name in recipe_data["order_ingredients"]:
            ingredient = self.find_ingredient(ingredient_name)
            if ingredient is not None:
                pyxel.blt(
                    icon_x,
                    y,
                    *ingredient.image,
                    colkey=TRANSPARENT_COLOR,
                )
                icon_x += ORDER_ICON_SPACING

        frames_left = order.get("frames_left")
        if isinstance(frames_left, int):
            pyxel.text(
                x,
                y + ORDER_TIMER_OFFSET_Y,
                str(frames_left // FPS),
                HUD_TEXT_COLOR,
            )

    def draw_chefs(self):
        """
        Draws both chefs
        """
        for chef in (self.chef1, self.chef2):
            pyxel.blt(
                chef.x,
                chef.y,
                *chef.image,
                colkey=TRANSPARENT_COLOR,
            )

    def draw_hud(self):
        """
        Draws the game interface.

        Displays:
        - score
        - failures
        - level
        - remaining time
        - pending orders
        """
        pyxel.text(
            HUD_SCORE_X,
            HUD_SCORE_Y,
            f"Score {self.score}",
            HUD_TEXT_COLOR,
        )
        pyxel.text(
            HUD_FAILURES_X,
            HUD_FAILURES_Y,
            f"Fails {self.failures}/{MAX_FAILURES}",
            HUD_TEXT_COLOR,
        )
        pyxel.text(
            HUD_TIME_X,
            HUD_TIME_Y,
            f"Time {max(0, self.service_frames_left // FPS)}",
            HUD_TEXT_COLOR,
        )
        pyxel.text(
            HUD_LEVEL_X,
            HUD_LEVEL_Y,
            f"Level {self.level}",
            HUD_TEXT_COLOR,
        )

        ticket_x = ORDER_START_X
        for order in self.pending_orders[:MAX_VISIBLE_ORDERS]:
            self.draw_order(order, ticket_x, ORDER_Y)
            ticket_x += ORDER_SPACING

        if self.game_over:
            pyxel.rect(
                GAME_OVER_RECT_X,
                GAME_OVER_RECT_Y,
                GAME_OVER_RECT_WIDTH,
                GAME_OVER_RECT_HEIGHT,
                GAME_OVER_RECT_COLOR,
            )
            pyxel.text(
                GAME_OVER_TITLE_X,
                GAME_OVER_TITLE_Y,
                "GAME OVER",
                HUD_TEXT_COLOR,
            )
            pyxel.text(
                GAME_OVER_SCORE_X,
                GAME_OVER_SCORE_Y,
                f"SCORE {self.score}",
                HUD_TEXT_COLOR,
            )

    def draw(self):
        """
        Draws the complete game scene.
        """
        pyxel.blt(
            0,
            0,
            BACKGROUND_IMAGE_BANK,
            0,
            0,
            self.width,
            self.height,
            TRANSPARENT_COLOR,
        )
        self.draw_drawer_ingredients()
        self.draw_station_dishes()
        self.draw_chefs()
        self.draw_hud()


if __name__ == "__main__":
    Board()