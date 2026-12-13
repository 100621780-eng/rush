from constants import (
    POS_CHORIZO,
    POS_EGGS,
    POS_ONION,
    POS_POTATO,
    POS_TOMATO,
)


class Ingredient:
    """
    Represents an ingredient used in recipes.

    Each ingredient has a unique name and a sprite
    associated with it.
    """

    # Maps ingredient names to their sprite coordinates
    SPRITES = {
        "chorizo": POS_CHORIZO,
        "potato": POS_POTATO,
        "onion": POS_ONION,
        "tomato": POS_TOMATO,
        "eggs": POS_EGGS,
    }

    def __init__(self, name: str):
        """
        Creates a new ingredient.

        :param name: Name of the ingredient.
        """

        # Standardize the string to avoid
        # problems with capital letters or spaces
        name = name.lower().strip()

        # Validate the ingredient name
        if name not in self.SPRITES:
            raise ValueError("Unknown ingredient: " + name)

        # Ingredient attributes
        self.name = name
        self.image = self.SPRITES[name]