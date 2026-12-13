from collections import Counter


class BlenderStation:
    """
    Represents the blender station.

    The blender combines processed ingredients and
    prepares recipes such as gazpacho.
    """

    @staticmethod
    def normalize(item):
        """
        Converts an ingredient into a uniform format.

        Returns:
        - ingredient name
        - whether it is chopped
        - whether it is cooked

        This allows ingredients stored as strings or
        dictionaries to be compared consistently.
        """

        if isinstance(item, dict):

            name = str(item.get("name", "")).strip().lower()

            chopped = bool(item.get("chopped", False))
            cooked = bool(item.get("cooked", False))

        else:

            name = str(item).strip().lower()

            chopped = name.startswith("chopped ")
            cooked = name.startswith("cooked ")

            if chopped:
                name = name.removeprefix("chopped ")

            if cooked:
                name = name.removeprefix("cooked ")

        # Standardise egg names
        if name in ("egg", "eggs"):
            name = "egg"

        return name, chopped, cooked

    @classmethod
    def act(cls, chef, station, board):
        """
        Handles interaction with the blender.

        Possible actions:
        - transfer dish ingredients into the blender
        - process ingredients
        - return the prepared recipe to the dish
        """

        # Only the upper chef can use the blender
        if getattr(chef, "_position", None) != "upper":
            return True

        # Chef must carry something
        if chef.hand is None:
            return False

        # Chef must carry a dish
        if not isinstance(chef.hand, dict):
            return True

        if chef.hand.get("type") != "dish":
            return True

        # Ingredients currently inside the blender
        contents = station.setdefault("content", [])

        if not isinstance(contents, list):
            contents = []
            station["content"] = contents

        # Ingredients currently in the dish
        ingredients = chef.hand.setdefault("ingredients", [])

        if not isinstance(ingredients, list):
            ingredients = []
            chef.hand["ingredients"] = ingredients

        # Transfer ingredients from dish to blender
        if ingredients:

            contents.extend(
                item.copy() if isinstance(item, dict) else item
                for item in ingredients
            )

            ingredients.clear()
            chef.hand.pop("prepared", None)

            return True

        # Nothing to blend
        if not contents:
            return True

        # Recipe required for gazpacho
        gazpacho = Counter({
            ("tomato", True): 1,
            ("onion", True): 1,
        })

        # Calculate actual blender contents
        actual = Counter(
            (name, chopped)
            for name, chopped, _cooked in (
                cls.normalize(item) for item in contents
            )
        )

        # Successful recipe
        if actual == gazpacho:

            ingredients.append({
                "name": "gazpacho",
                "chopped": True,
                "cooked": True,
            })

            chef.hand["prepared"] = "gazpacho"

        # Invalid recipe
        else:

            ingredients.clear()
            chef.hand.pop("prepared", None)

        # Empty blender contents
        contents.clear()

        return True