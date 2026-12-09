from station import Station

class Drawer(Station):
    """We create a class for the drawer"""

    def __init__(self, x, y, object_name):
        """ Init method of the class
        :param x: the x of the drawer
        :param y: the y of the drawer
        :param object_name: what is on the drawer
        """
        super().__init__(x, y)  #Inheritance to avoid code, we access to
        # Station, the mother class
        self._object_name = object_name

    @property
    def object_name(self):
        """Returns the ingredient or equipment that is on the drawer."""
        return self._object_name