import random
import pyxel
from chef import Chef
from ingredients import Ingredient
from recipe import Recipe


class Board:
    """Representa el tablero principal y el bucle del juego en Pyxel."""

    def __init__(self):
        """Inicializa los elementos del tablero y arranca la aplicación Pyxel."""
        self.width = 192
        self.height = 176
        self.chef1 = Chef(self.width // 2, 64, "upper")
        self.chef2 = Chef(self.width // 2, 128, "lower")

        # En Board.__init__ (tras crear chef1 y chef2):
        self.stations = {
            # Fila superior (row 0)
            (0, 0): {"type": "drawer", "item": "onion"},
            (1, 0): {"type": "drawer", "item": "eggs"},
            (2, 0): {"type": "drawer", "item": "chorizo"},
            (4, 0): {"type": "chopping_board", "content": None},
            (6, 0): {"type": "blender", "content": None},
            # Fila inferior (row 8)
            (0, 8): {"type": "drawer", "item": "tomato"},
            (1, 8): {"type": "drawer", "item": "potato"},
            (5, 8): {"type": "chopping_board", "content": None},
            (7, 8): {"type": "pan", "content": None},
            (9, 8): {"type": "plates"},
            # En Board.__init__, añade estas casillas a self.stations:
            (3, 0): {"type": "free_worktop", "dish": None},
            (5, 0): {"type": "free_worktop", "dish": None},
            (7, 0): {"type": "free_worktop", "dish": None},
            (2, 8): {"type": "free_worktop", "dish": None},
            (3, 8): {"type": "free_worktop", "dish": None},
            (6, 8): {"type": "free_worktop", "dish": None},
            (1, 4): {"type": "pass", "dish": None},
            (3, 4): {"type": "pass", "dish": None},
            (7, 4): {"type": "pass", "dish": None},
            (10, 4): {"type": "pass", "dish": None},
        }


        names = ("chorizo", "potato", "onion", "tomato", "eggs")
        self.ingredients = [Ingredient(name) for name in names]

        self.recipes = [
            Recipe("Eggs with chorizo", ["Eggs", "Chorizo"], (0, 192, 32, 16, 16)),
            Recipe("Gazpacho", ["Tomato", "Onion"], (0, 32, 32, 16, 16)),
            Recipe("Omelette", ["Eggs", "Potato"], (0, 128, 48, 16, 16)),
        ]
        self.current_recipe = random.choice(self.recipes)

        pyxel.init(
            self.width,
            self.height,
            title="Pyxel game demo",
            display_scale=4,
        )
        pyxel.load("game1.pyxres")
        pyxel.run(self.update, self.draw)

    @property
    def width(self) -> int:
        """Devuelve el ancho de la pantalla."""
        return self.__width

    @width.setter
    def width(self, width: int):
        if not isinstance(width, int):
            raise TypeError("The width must be an integer")
        if width < 1:
            raise ValueError("The width must be a positive integer")
        self.__width = width

    @property
    def height(self) -> int:
        """Devuelve el alto de la pantalla."""
        return self.__height

    @height.setter
    def height(self, height: int):
        if not isinstance(height, int):
            raise TypeError("The height must be an integer")
        if height < 1:
            raise ValueError("The height must be a positive integer")
        self.__height = height

    def update(self):
        """Actualiza el estado del juego en cada fotograma."""
        if pyxel.btn(pyxel.KEY_Q):
            pyxel.quit()

        if pyxel.btn(pyxel.KEY_LEFT):
            self.chef1.move("left", self)
        if pyxel.btn(pyxel.KEY_RIGHT):
            self.chef1.move("right", self)
        if pyxel.btn(pyxel.KEY_UP):
            self.chef1.move("up", self)
        if pyxel.btn(pyxel.KEY_DOWN):
            self.chef1.move("down", self)
        if pyxel.btnp(pyxel.KEY_RSHIFT):
            self.chef1.act(self)

        if pyxel.btn(pyxel.KEY_A):
            self.chef2.move("left", self)
        if pyxel.btn(pyxel.KEY_D):
            self.chef2.move("right", self)
        if pyxel.btn(pyxel.KEY_W):
            self.chef2.move("up", self)
        if pyxel.btn(pyxel.KEY_S):
            self.chef2.move("down", self)
        if pyxel.btnp(pyxel.KEY_LSHIFT):
            self.chef2.act(self)


    def draw(self):
        """Dibuja los elementos del tablero y los personajes en pantalla."""
        pyxel.blt(0, 0, 2, 0, 0, 256, 192, 14)

        pyxel.blt(self.chef1.x, self.chef1.y, *self.chef1.image, colkey=14)

        pyxel.blt(self.chef2.x, self.chef2.y, *self.chef2.image, colkey=14)


        pyxel.text(10, 1, f"({self.chef1.x}, {self.chef1.y})", 7)
        pyxel.text(10, 10, f"({self.chef2.x}, {self.chef2.y})", 7)

        pyxel.blt(32, 32, *self.ingredients[0].image, colkey=14)
        pyxel.blt(16, 160, *self.ingredients[1].image, colkey=14)
        pyxel.blt(0, 32, *self.ingredients[2].image, colkey=14)
        pyxel.blt(0, 160, *self.ingredients[3].image, colkey=14)
        pyxel.blt(16, 32, *self.ingredients[4].image, colkey=14)

        pyxel.text(70, 0, self.current_recipe.name, 7)
        pyxel.blt(70, 8, *self.current_recipe.image, colkey=14)

        x_recipe = 90
        y_recipe = 8
        for ingredient_name in self.current_recipe.ingredients:
            for ingredient in self.ingredients:
                if ingredient.name.lower() == ingredient_name.lower():
                    pyxel.blt(x_recipe, y_recipe, *ingredient.image, colkey=14)
                    x_recipe += 20



# Dibujar platos dejados en estaciones (free_worktop, pass, etc.)
        for (col, row), station in self.stations.items():
            if station.get("dish") is not None:
                px = col * 16
                py = 32 + row * 16
                # Si tienes un sprite de plato vacío en pyxres, usa pyxel.blt(px, py, ...)
                # Como prueba visual rápida, dibuja un marco/texto en la casilla:
                pyxel.rectb(px + 2, py + 2, 12, 12, 7)
                pyxel.text(px + 2, py + 5, "P", 10)