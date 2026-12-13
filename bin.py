class BinStation:
    """
    Represents the bin station.

    The bin is used to discard the contents of a dish
    without removing the dish itself.
    """

    @classmethod
    def act(cls, chef, station, board):
        """
        Empties the contents of a dish carried by a chef.

        :param chef: Chef interacting with the bin.
        :param station: Bin station.
        :param board: Game board.
        :return: True if the interaction was processed.
        """

        # The chef is not carrying anything
        if chef.hand is None:
            return False

        # The chef is carrying something that is not a dish
        if not isinstance(chef.hand, dict):
            return True

        # Make sure the carried object is a dish
        if chef.hand.get("type") != "dish":
            return True

        # Retrieve the ingredient list
        ingredients = chef.hand.setdefault("ingredients", [])

        # Safety check in case ingredients was modified incorrectly
        if not isinstance(ingredients, list):
            ingredients = []
            chef.hand["ingredients"] = ingredients

        # Remove all ingredients from the dish
        ingredients.clear()

        # Remove any prepared recipe information
        chef.hand.pop("prepared", None)

        return True