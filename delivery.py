class DeliveryStation:
    """
    Represents the delivery station.

    Finished dishes are delivered here in order
    to complete customer orders and score points.
    """

    @classmethod
    def act(cls, chef, station, board):
        """
        Handles the interaction between a chef
        and the delivery station.

        If the chef is carrying a dish, the dish
        is delivered and removed from the chef's hand.
        """

        # The chef is not carrying anything
        if chef.hand is None:
            return False

        # Safety check to ensure the carried object
        # can be processed as a dish
        if not isinstance(chef.hand, dict):
            return True

        # Send the dish to the board delivery system
        board.deliver(chef.hand)

        # Remove the delivered dish from the chef
        chef.hand = None

        return True