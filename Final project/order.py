from recipe import Recipe

class Order:
        def __init__(self,recipe: Recipe):
                """Creates an order"""
                self._recipe = recipe
                self._remaining_time = recipe.time_limit

        @property
        def recipe(self):
                """Returns the recipe of the order"""
                return self._recipe

        @property
        def remaining_time(self):
                """Returns the remaining time of the order"""
                return self._remaining_time

        def update(self):
                """discounts the remaining time"""
                if self._remaining_time > 0:
                        self._remaining_time -= 1

        def expired(self):
                """Checks if the order is expired"""
                return self._remaining_time <= 0