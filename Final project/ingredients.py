class Ingredient:
    """
    This class contains an ingredient.

    An ingredient has a name and different states:
    chopped, cooked and blended.

    The image is a read-only attribute that depends on the
    ingredient name.
    """

    def __init__(self, name: str):
        """
        Initializes an ingredient.

        :param name: Name of the ingredient.
        """

        self.name = name
        self._chopped = False
        self._cooked = False
        self._blended = False

    @property
    def name(self) -> str:
        """Returns the ingredient name."""
        return self.__name

    @name.setter
    def name(self, value: str):
        """
        Sets the ingredient name.

        :param value: Name of the ingredient.
        """

        NAMES = ("chorizo", "potato", "onion", "tomato", "eggs")

        if not isinstance(value, str):
            raise TypeError(
                "The name of the ingredient must be a string."
            )

        elif value.lower() not in NAMES:
            raise ValueError(
                "The valid names are " + str(NAMES)
            )

        else:
            self.__name = value.lower()

    @property
    def chopped(self) -> bool:
        """Checks whether the ingredient is chopped."""
        return self._chopped

    @property
    def cooked(self) -> bool:
        """Checks whether the ingredient is cooked."""
        return self._cooked

    @property
    def blended(self) -> bool:
        """Checks whether the ingredient is blended."""
        return self._blended

    def chop(self):
        """Marks the ingredient as chopped."""
        self._chopped = True

    def cook(self):
        """Marks the ingredient as cooked."""
        self._cooked = True

    def blend(self):
        """Marks the ingredient as blended."""
        self._blended = True

    @property
    def image(self) -> tuple:
        """
        Returns the sprite associated with the ingredient.
        """

        images_raw = {
            "tomato": (1, 0, 0, 16, 16),
            "potato": (1, 64, 0, 16, 16),
            "onion": (1, 0, 16, 16, 16),
            "chorizo": (1, 32, 16, 16, 16),
            "eggs": (1, 32, 0, 16, 16),
        }

        return images_raw[self.name]