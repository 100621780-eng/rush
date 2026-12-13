class DrawerStation:
    """
    Represents an ingredient drawer.

    Ingredient drawers provide raw ingredients that
    can be added to a dish carried by a chef.
    """

    @classmethod
    def act(cls, chef, station, board):
        """
        Handles the interaction between a chef
        and an ingredient drawer.

        When the chef is carrying a dish, a new
        ingredient is added to that dish.
        """

        # The chef must be carrying something
        if chef.hand is None:
            return False

        # The carried object must be a dish
        if not isinstance(chef.hand, dict):
            return True

        if chef.hand.get("type") != "dish":
            return True

        # Retrieve the ingredient stored in the drawer
        item_name = station.get("item")

        if not isinstance(item_name, str):
            return True

        # Standardise the ingredient name
        item_name = item_name.strip().lower()

        # Treat "egg" and "eggs" as the same ingredient
        if item_name in ("egg", "eggs"):
            item_name = "egg"

        # Retrieve the dish ingredients list
        ingredients = chef.hand.setdefault(
            "ingredients",
            []
        )

        if not isinstance(ingredients, list):
            ingredients = []
            chef.hand["ingredients"] = ingredients

        # Add a new raw ingredient to the dish
        ingredients.append({
            "name": item_name,
            "chopped": False,
            "cooked": False,
        })

        # Any modification invalidates a previously
        # prepared recipe
        chef.hand.pop("prepared", None)

        return True