from collections import Counter


class PanStation:
    """
    Represents the frying pan station.

    The pan is used to cook ingredients and prepare
    recipes such as omelet and eggs with chorizo.
    """

    @staticmethod
    def normalize(item):
        """
        Converts an ingredient into a standard format.

        Returns:
        - ingredient name
        - chopped state
        - cooked state

        This allows ingredients stored in different
        formats to be compared consistently.
        """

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

            chopped = name.startswith("chopped ")
            cooked = name.startswith("cooked ")

            if chopped:
                name = name.removeprefix("chopped ")

            if cooked:
                name = name.removeprefix("cooked ")

        # Standardize egg names
        if name in ("egg", "eggs"):
            name = "egg"

        return name, chopped, cooked

    @classmethod
    def act(cls, chef, station, board):
        """
        Handles interaction between a chef
        and the frying pan.

        The pan can:
        - receive ingredients from a dish
        - cook a valid recipe
        - return the prepared dish
        """

        # Only the lower chef can use the pan
        if getattr(chef, "_position", None) != "lower":
            return True

        # Chef must carry a dish
        if chef.hand is None:
            return False

        if not isinstance(chef.hand, dict):
            return True

        if chef.hand.get("type") != "dish":
            return True

        # Ingredients currently inside the pan
        contents = station.setdefault("content", [])

        if not isinstance(contents, list):

            contents = []

            station["content"] = contents

        # Ingredients currently carried in the dish
        ingredients = chef.hand.setdefault(
            "ingredients",
            []
        )

        if not isinstance(ingredients, list):

            ingredients = []

            chef.hand["ingredients"] = ingredients

        # Transfer ingredients from dish to pan
        if ingredients:

            contents.extend(
                item.copy() if isinstance(item, dict)
                else item
                for item in ingredients
            )

            ingredients.clear()

            chef.hand.pop("prepared", None)

            return True

        # Nothing to cook
        if not contents:
            return True

        # Recipe definition for omelet
        tortilla = Counter({
            ("potato", True): 1,
            ("onion", True): 1,
            ("egg", False): 1,
        })

        # Recipe definition for eggs with chorizo
        eggs_chorizo = Counter({
            ("potato", True): 1,
            ("egg", False): 1,
            ("chorizo", True): 1,
        })

        # Calculate actual ingredients inside the pan
        actual = Counter(
            (name, chopped)
            for name, chopped, _cooked in (
                cls.normalize(item)
                for item in contents
            )
        )

        result = None

        # Check which recipe was prepared
        if actual == tortilla:
            result = "tortilla"

        elif actual == eggs_chorizo:
            result = "eggs_chorizo"

        # Empty the pan after cooking
        contents.clear()

        # Invalid recipe
        if result is None:

            ingredients.clear()

            chef.hand.pop("prepared", None)

            return True

        # Store the prepared recipe in the dish
        ingredients.append({
            "name": result,
            "chopped": True,
            "cooked": True,
        })

        chef.hand["prepared"] = result

        return True