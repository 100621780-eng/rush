class WorktopStation:
    """
    Represents a worktop or transfer surface.

    Worktops are used to temporarily store dishes,
    exchange dishes between chefs and transfer
    ingredients from one dish to another.
    """

    @classmethod
    def act(cls, chef, station, board):
        """
        Handles the interaction between a chef
        and a worktop.

        Possible actions:
        - pick up a dish from the worktop
        - place a dish on the worktop
        - combine ingredients from two dishes
        """

        # The chef is carrying nothing
        if chef.hand is None:

            # Pick up the dish stored on the worktop
            station_dish = station.get("dish")

            if isinstance(station_dish, dict):

                chef.hand = station_dish

                station["dish"] = None

            return True

        # The chef must be carrying a dish
        if not isinstance(chef.hand, dict):
            return True

        if chef.hand.get("type") != "dish":
            return True

        # Retrieve dish stored on the worktop
        station_dish = station.get("dish")

        # Empty worktop -> place the carried dish
        if not isinstance(station_dish, dict):

            station["dish"] = chef.hand

            chef.hand = None

            return True

        # Finished recipes cannot be modified
        if station_dish.get("prepared") is not None:
            return True

        # Ingredients carried by the chef
        ingredients = chef.hand.setdefault(
            "ingredients",
            []
        )

        if not isinstance(ingredients, list):

            ingredients = []

            chef.hand["ingredients"] = ingredients

        # Ingredients stored on the worktop dish
        station_ingredients = station_dish.setdefault(
            "ingredients",
            []
        )

        if not isinstance(station_ingredients, list):

            station_ingredients = []

            station_dish["ingredients"] = station_ingredients

        # Transfer all ingredients from the carried dish
        # to the worktop dish
        station_ingredients.extend(
            item.copy() if isinstance(item, dict) else item
            for item in ingredients
        )

        # Return the merged dish to the chef
        chef.hand = station_dish

        station["dish"] = None

        return True