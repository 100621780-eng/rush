"""Create a class for recipes"""
class Recipe:
    def __init__(self,name,ingredients,image):
        """This init method sets the attributes of the recipe class."""
        """:param name: the name of the recipe
        :param ingredients: the ingredients of the recipe, it is a list
        :param equipment: shows what equipments need to be used for the recipe
        :param points: the points we obtain
        :param time_limit: the time we have to prepare a recipe
        :param penalty: points that we lose if we fail"""
        self._name = name
        self._ingredients = ingredients
        self._image = image

    @property
    def name(self):
        return self._name #Returns the name of the recipe

    @property
    def ingredients(self):
        return self._ingredients #Returns the name of the ingredients we need
        # for the recipe

    @property
    def image(self):
        return self._image


