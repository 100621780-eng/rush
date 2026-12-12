import random
from typing import Any

import pyxel

from chef import Chef
from constants import (
    POS_CHOP_CHORIZO,
    POS_CHOP_ONION,
    POS_CHOP_POTATO,
    POS_CHOP_TOMATO,
    POS_PLATE,
)
from ingredients import Ingredient
from recipe import Recipe


EMPTY_PLATE_IMAGE = POS_PLATE
TRANSPARENT_COLOR = 14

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


class Board:
    FPS = 30
    SERVICE_SECONDS = 180
    SERVICE_FRAMES = SERVICE_SECONDS * FPS
    FIRST_ORDER_FRAMES = 3 * FPS
    MAX_WAITING_ORDERS = 3

    RECIPE_DATA = {
        "gazpacho": {
            "points": 10,
            "penalty": 5,
            "time_limit": 48 * FPS,
        },
        "tortilla": {
            "points": 12,
            "penalty": 6,
            "time_limit": 60 * FPS,
        },
        "eggs_chorizo": {
            "points": 12,
            "penalty": 6,
            "time_limit": 60 * FPS,
        },
    }

    def __init__(self):
        self.width = 192
        self.height = 176

        self.chef1 = Chef(96, 64, "upper")
        self.chef2 = Chef(96, 128, "lower")

        self.stations: dict[tuple[int, int], dict[str, Any]] = {
            (0, 0): {"type": "drawer", "item": "onion"},
            (1, 0): {"type": "drawer", "item": "eggs"},
            (2, 0): {"type": "drawer", "item": "chorizo"},
            (3, 0): {"type": "free_worktop", "dish": None},
            (4, 0): {"type": "chopping_board", "content": None},
            (5, 0): {"type": "free_worktop", "dish": None},
            (6, 0): {"type": "blender", "content": []},
            (7, 0): {"type": "free_worktop", "dish": None},
            (11, 0): {"type": "delivery", "content": None},

            (0, 8): {"type": "drawer", "item": "tomato"},
            (1, 8): {"type": "drawer", "item": "potato"},
            (2, 8): {"type": "free_worktop", "dish": None},
            (3, 8): {"type": "free_worktop", "dish": None},
            (5, 8): {"type": "chopping_board", "content": None},
            (6, 8): {"type": "free_worktop", "dish": None},
            (7, 8): {"type": "pan", "content": []},
            (9, 8): {"type": "plates", "dish": None},

            (5, 4): {"type": "bin", "content": None},
            (1, 4): {"type": "pass", "dish": None},
            (3, 4): {"type": "pass", "dish": None},
            (7, 4): {"type": "pass", "dish": None},
            (10, 4): {"type": "pass", "dish": None},
        }

        ingredient_names = (
            "chorizo",
            "potato",
            "onion",
            "tomato",
            "eggs",
        )

        self.ingredients = [
            Ingredient(name)
            for name in ingredient_names
        ]

        self.recipes = [
            Recipe(
                "Gazpacho",
                ["Tomato", "Onion"],
                (0, 32, 32, 16, 16),
            ),
            Recipe(
                "Spanish Omelette",
                ["Eggs", "Potato", "Onion"],
                (0, 128, 48, 16, 16),
            ),
            Recipe(
                "Broken Eggs with Chorizo",
                ["Eggs", "Chorizo", "Potato"],
                (0, 192, 48, 16, 16),
            ),
        ]

        self.level = 1
        self.score = 0
        self.failures = 0
        self.frames_elapsed = 0
        self.service_frames_left = self.SERVICE_FRAMES
        self.pending_orders: list[dict[str, Any]] = []
        self.next_order_frame = self.FIRST_ORDER_FRAMES
        self.orders_spawned = 0
        self.orders_this_level = 4
        self.order_spacing = (
            self.SERVICE_FRAMES - self.FIRST_ORDER_FRAMES
        ) // 3
        self.game_over = False

        pyxel.init(
            self.width,
            self.height,
            title="Service Rush",
            display_scale=4,
        )
        pyxel.load("game1.pyxres")
        pyxel.playm(0, loop=True)
        pyxel.run(self.update, self.draw)

    def reset_stations(self):
        for station in self.stations.values():
            station["dish"] = None
            station_type = station.get("type")

            if station_type in ("blender", "pan"):
                station["content"] = []

            elif station_type in ("chopping_board", "bin"):
                station["content"] = None

    def start_level(self):
        self.level += 1
        self.frames_elapsed = 0
        self.service_frames_left = self.SERVICE_FRAMES
        self.pending_orders = []
        self.next_order_frame = self.FIRST_ORDER_FRAMES
        self.orders_spawned = 0
        self.orders_this_level = self.level + 3
        self.order_spacing = (
            self.SERVICE_FRAMES - self.FIRST_ORDER_FRAMES
        ) // max(1, self.orders_this_level - 1)

        self.chef1.hand = None
        self.chef2.hand = None

        self.chef1.x = 96
        self.chef1.y = 64
        self.chef2.x = 96
        self.chef2.y = 128

        self.chef1.clamp_position(self.width)
        self.chef2.clamp_position(self.width)
        self.reset_stations()

    def spawn_order(self):
        recipe_name = random.choice(
            ("gazpacho", "tortilla", "eggs_chorizo")
        )

        self.pending_orders.append({
            "recipe": recipe_name,
            "frames_left": self.RECIPE_DATA[recipe_name]["time_limit"],
        })
        self.orders_spawned += 1

    def lose_order(self, order: dict[str, Any]):
        if order not in self.pending_orders:
            return

        recipe_name = order["recipe"]

        if not isinstance(recipe_name, str):
            return

        recipe_data = self.RECIPE_DATA[recipe_name]
        self.pending_orders.remove(order)
        self.score = max(0, self.score - recipe_data["penalty"])
        self.failures += 1
        pyxel.play(3, 5)

    def deliver(self, dish: dict[str, Any] | None):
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
            if order["recipe"] == prepared:
                self.pending_orders.remove(order)
                self.score += self.RECIPE_DATA[prepared]["points"]
                pyxel.play(3, 4)
                return

        self.failures += 1
        pyxel.play(3, 5)

    def update_game_state(self):
        if self.game_over:
            return

        self.frames_elapsed += 1
        self.service_frames_left -= 1

        if (
            self.orders_spawned < self.orders_this_level
            and self.frames_elapsed >= self.next_order_frame
            and len(self.pending_orders) < self.MAX_WAITING_ORDERS
        ):
            self.spawn_order()
            self.next_order_frame += self.order_spacing

        for order in self.pending_orders[:]:
            order["frames_left"] -= 1

            if order["frames_left"] <= 0:
                self.lose_order(order)

        if self.failures >= 3:
            self.game_over = True
            pyxel.stop()
            return

        if self.service_frames_left <= 0:
            self.start_level()

    def update(self):
        if pyxel.btnp(pyxel.KEY_Q):
            pyxel.quit()

        self.update_game_state()

        if self.game_over:
            return

        if pyxel.btn(pyxel.KEY_A):
            self.chef1.move("left", self)
        if pyxel.btn(pyxel.KEY_D):
            self.chef1.move("right", self)
        if pyxel.btn(pyxel.KEY_W):
            self.chef1.move("up", self)
        if pyxel.btn(pyxel.KEY_S):
            self.chef1.move("down", self)
        if pyxel.btnp(pyxel.KEY_LSHIFT):
            self.chef1.act(self)

        if pyxel.btn(pyxel.KEY_LEFT):
            self.chef2.move("left", self)
        if pyxel.btn(pyxel.KEY_RIGHT):
            self.chef2.move("right", self)
        if pyxel.btn(pyxel.KEY_UP):
            self.chef2.move("up", self)
        if pyxel.btn(pyxel.KEY_DOWN):
            self.chef2.move("down", self)
        if pyxel.btnp(pyxel.KEY_RSHIFT):
            self.chef2.act(self)

    def find_ingredient(
        self,
        name: str | None,
    ) -> Ingredient | None:
        if name is None:
            return None

        normalized_name = name.lower()

        if normalized_name in ("egg", "eggs"):
            normalized_name = "eggs"

        for ingredient in self.ingredients:
            if ingredient.name.lower() == normalized_name:
                return ingredient

        return None

    def draw_drawer_ingredients(self):
        for (station_col, station_row), station in self.stations.items():
            if station.get("type") != "drawer":
                continue

            item_name = station.get("item")

            if not isinstance(item_name, str):
                continue

            ingredient = self.find_ingredient(item_name)

            if ingredient is None:
                continue

            px = station_col * 16
            py = 32 + station_row * 16

            pyxel.blt(
                px,
                py,
                *ingredient.image,
                colkey=TRANSPARENT_COLOR,
            )

    def draw_station_dishes(self):
        for (station_col, station_row), station in self.stations.items():
            dish_value = station.get("dish")

            if not isinstance(dish_value, dict):
                continue

            dish_x = station_col * 16
            dish_y = 32 + station_row * 16
            contents = dish_value.get("ingredients")

            if not isinstance(contents, list) or len(contents) == 0:
                pyxel.blt(
                    dish_x,
                    dish_y,
                    *EMPTY_PLATE_IMAGE,
                    colkey=0,
                )
                continue

            prepared_name = dish_value.get("prepared")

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

            first_content = contents[0]

            if isinstance(first_content, dict):
                raw_name = first_content.get("name")

                if raw_name is None:
                    continue

                name = str(raw_name).lower()
                chopped = bool(
                    first_content.get("chopped", False)
                )
            elif isinstance(first_content, str):
                name = first_content.lower()
                chopped = name.startswith("chopped ")
            else:
                continue

            name = name.removeprefix("chopped ")
            name = name.removeprefix("cooked ")

            if name in ("egg", "eggs"):
                name = "eggs"

            ingredient_sprite = None

            if chopped:
                ingredient_sprite = CHOPPED_INGREDIENT_IMAGES.get(name)

            if ingredient_sprite is None:
                ingredient = self.find_ingredient(name)

                if ingredient is not None:
                    ingredient_sprite = ingredient.image

            if ingredient_sprite is not None:
                pyxel.blt(
                    dish_x,
                    dish_y,
                    *ingredient_sprite,
                    colkey=TRANSPARENT_COLOR,
                )

    def draw_order(
        self,
        order: dict[str, Any],
        x: int,
        y: int,
    ):
        recipe_name = order["recipe"]

        if not isinstance(recipe_name, str):
            return

        recipe_sprite = None
        ingredient_names: list[str] = []

        if recipe_name == "gazpacho":
            recipe_sprite = (0, 32, 32, 16, 16)
            ingredient_names = ["Tomato", "Onion"]

        elif recipe_name == "tortilla":
            recipe_sprite = (0, 128, 48, 16, 16)
            ingredient_names = ["Eggs", "Potato", "Onion"]

        elif recipe_name == "eggs_chorizo":
            recipe_sprite = (0, 192, 48, 16, 16)
            ingredient_names = ["Eggs", "Chorizo", "Potato"]

        if recipe_sprite is not None:
            pyxel.blt(
                x,
                y,
                *recipe_sprite,
                colkey=TRANSPARENT_COLOR,
            )

            icon_x = x + 18

            for ingredient_name in ingredient_names:
                ingredient = self.find_ingredient(ingredient_name)

                if ingredient is not None:
                    pyxel.blt(
                        icon_x,
                        y,
                        *ingredient.image,
                        colkey=TRANSPARENT_COLOR,
                    )
                    icon_x += 16

        frames_left = order["frames_left"]

        if isinstance(frames_left, int):
            seconds_left = frames_left // self.FPS
            pyxel.text(x, y + 17, str(seconds_left), 7)

    def draw(self):
        pyxel.blt(
            0,
            0,
            2,
            0,
            0,
            self.width,
            self.height,
            TRANSPARENT_COLOR,
        )

        self.draw_drawer_ingredients()
        self.draw_station_dishes()

        pyxel.blt(
            self.chef1.x,
            self.chef1.y,
            *self.chef1.image,
            colkey=TRANSPARENT_COLOR,
        )

        pyxel.blt(
            self.chef2.x,
            self.chef2.y,
            *self.chef2.image,
            colkey=TRANSPARENT_COLOR,
        )

        ticket_x = 2

        for order in self.pending_orders[:3]:
            self.draw_order(order, ticket_x, 8)
            ticket_x += 62

        pyxel.text(145, 1, f"Score {self.score}", 7)
        pyxel.text(145, 9, f"Fails {self.failures}/3", 7)
        pyxel.text(
            145,
            17,
            f"Time {max(0, self.service_frames_left // self.FPS)}",
            7,
        )
        pyxel.text(2, 1, f"Level {self.level}", 7)

        if self.game_over:
            pyxel.rect(45, 72, 102, 32, 0)
            pyxel.text(71, 84, "GAME OVER", 7)
            pyxel.text(67, 94, f"SCORE {self.score}", 7)


if __name__ == "__main__":
    Board()