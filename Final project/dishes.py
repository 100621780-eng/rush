class Dish:

    def __init__(self):
        self._ingredients = []

    @property
    def recipe(self):

        if self._ingredients == ["tomato", "onion"]:
            return "Gazpacho"

        elif self._ingredients == ["potato", "eggs"]:
            return "Omelette"

        elif self._ingredients == ["eggs", "chorizo"]:
            return "Eggs with Chorizo"

        return None