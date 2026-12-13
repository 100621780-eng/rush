class PlatesStation:
    """
    Represents the plate stack station.

    This station provides empty dishes that chefs
    can use to collect ingredients and prepare recipes.
    """

    @classmethod
    def act(cls, chef, _station, _board):
        """
        Handles interaction with the plate stack.

        If the chef is not carrying anything,
        a new empty dish is assigned.
        """

        # The chef already carries an object
        if chef.hand is not None:
            return False

        # Create a new empty dish
        chef.hand = {
            "type": "dish",
            "ingredients": [],
        }

        return True