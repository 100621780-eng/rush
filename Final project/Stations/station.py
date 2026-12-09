class Station:
    """We create a class for the stations"""

    def __init__(self, x, y):
        self._x = x
        self._y = y
        """ Init method of the class
        :param x: the x of the station
        :param y: the y of the station
        """
    @property
    def x(self):
        """Returns the x coordinate of the station."""
        return self._x

    @property
    def y(self):
        """Returns the y coordinate of the station."""
        return self._y