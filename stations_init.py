"""
Registry of all station types available in the game.

Each station type is associated with the class responsible
for handling its interactions.
"""

from bin import BinStation
from blender import BlenderStation
from chopping_board import ChoppingBoardStation
from delivery import DeliveryStation
from drawer import DrawerStation
from pan import PanStation
from plates import PlatesStation
from worktop import WorktopStation


# Maps station names to the class that implements
# the corresponding behaviour.
STATION_CLASSES = {

    # Removes ingredients from dishes
    "bin": BinStation,

    # Processes ingredients required for gazpacho
    "blender": BlenderStation,

    # Chops ingredients
    "chopping_board": ChoppingBoardStation,

    # Delivers finished dishes
    "delivery": DeliveryStation,

    # Provides ingredients
    "drawer": DrawerStation,

    # Cooks recipes such as omelette
    "pan": PanStation,

    # Provides empty dishes
    "plates": PlatesStation,

    # General work surface
    "free_worktop": WorktopStation,

    # Surface used to pass dishes between chefs
    "pass": WorktopStation,
}