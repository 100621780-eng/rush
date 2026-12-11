from constants import (
    POS_CHORIZO,
    POS_TOMATO,
    POS_EGGS,
    POS_POTATO,
    POS_ONION,
)


class Ingredient:
    SPRITES = {
        "chorizo": POS_CHORIZO,
        "potato": POS_POTATO,
        "onion": POS_ONION,
        "tomato": POS_TOMATO,
        "eggs": POS_EGGS,
    }

    def __init__(self, name: str):
        name = name.lower()

        if name not in self.SPRITES:
            raise ValueError("Unknown ingredient: " + name)

        self.name = name
        self.image = self.SPRITES[name]