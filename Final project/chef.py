from constants import X_DIMENSION_OF_KITCHEN

TILE_SIZE = 16
BOARD_TOP_Y = 32  # El service board ocupa los primeros 32 px (192x32)


class Chef:
    """Representa a uno de los chefs de la cocina y su estado."""

    def __init__(self, x: int, y: int, pos: str, hand=None):
        """Inicializa un chef en su posición, zona y estado de carga."""
        self.x = x
        self.y = y
        self.acting = False
        self._direction = "down"
        self._hand = hand  # None o una instancia de Dish

        positions = ("upper", "lower")
        if not isinstance(pos, str):
            raise TypeError("The position of the Chef must be a str")
        if pos.lower() not in positions:
            raise ValueError("The valid positions are " + str(positions))

        self.__position = pos.lower()

    @property
    def hand(self):
        """Devuelve el objeto (normalmente un plato) que lleva el chef o None."""
        return self._hand

    @hand.setter
    def hand(self, dish):
        """Asigna un plato o None a la mano del chef."""
        self._hand = dish

    @property
    def image(self):

        # CHEF SUPERIOR
        if self.__position == "upper":

            if self._hand is not None:

                if self._direction == "up":
                    return (0, 32, 16, 16, 16)

                return (0, 32, 0, 16, 16)

            else:

                if self._direction == "up":
                    return (0, 0, 16, 16, 16)

                return (0, 0, 0, 16, 16)

        # CHEF INFERIOR
        else:

            if self._hand is not None:

                if self._direction == "up":
                    return (0, 48, 16, 16, 16)

                return (0, 48, 0, 16, 16)

            else:

                if self._direction == "up":
                    return (0, 16, 16, 16, 16)

                return (0, 16, 0, 16, 16)

    def sprite_for_target(self, target_type: str | None) -> tuple:
        """Devuelve un sprite especial si mira la pila de platos sin nada en mano."""
        if self._hand is None and target_type == "plates":
            return (0, 32, 0, 16, 16)
        return self.image

    def facing_cell(self) -> tuple[int, int]:
        """Devuelve la columna y fila (0..11, 0..8) de la casilla que mira."""
        center_x = self.x + TILE_SIZE // 2
        center_y = self.y + TILE_SIZE // 2

        col = center_x // TILE_SIZE
        row = (center_y - BOARD_TOP_Y) // TILE_SIZE

        if self._direction == "left":
            col -= 1
        elif self._direction == "right":
            col += 1
        elif self._direction == "up":
            row -= 1
        elif self._direction == "down":
            row += 1

        return (col, row)

    def move(self, direction: str, board: "Board"):
        """Mueve al chef un píxel en la dirección indicada dentro de su zona."""
        directions = ("left", "right", "up", "down")
        if not isinstance(direction, str):
            raise TypeError("The direction must be a string")
        if direction.lower() not in directions:
            raise ValueError("The direction must be in " + str(directions))

        direction = direction.lower()
        self._direction = direction
        sprite_w = self.image[3]
        sprite_h = self.image[4]

        if direction == "right" and self.x + sprite_w < X_DIMENSION_OF_KITCHEN:
            self.x += 1
        elif direction == "left" and self.x > 0:
            self.x -= 1
        elif self.__position == "upper":
            if direction == "up" and self.y > 48:
                self.y -= 1
            elif direction == "down" and self.y + sprite_h < 96:
                self.y += 1
        elif self.__position == "lower":
            if direction == "up" and self.y > 112:
                self.y -= 1
            elif direction == "down" and self.y + sprite_h < 160:
                self.y += 1

    def act(self, board: "Board"):
        col, row = self.facing_cell()

        print(
            "Chef:", self.__position,
            "Facing:", col, row,
            "Station:", getattr(board, "stations", {}).get((col, row))
        )

        print(
            "Chef:",
            self.__position,
            "Facing:",
            col,
            row
        )

        """Interactúa con la casilla frente al chef según lo que lleve en mano."""
        self.acting = not self.acting
        col, row = self.facing_cell()
        if not (0 <= col < 12 and 0 <= row < 9):
            return

        station = getattr(board, "stations", {}).get((col, row))
        if station is None:
            return

        station_type = station.get("type")

        # 1. Manos vacías -> sacar de pila de platos o recoger plato dejado
        if self._hand is None:
            if station_type == "plates":
                self._hand = {"type": "dish", "ingredients": []}
            elif station.get("dish") is not None:
                self._hand = station["dish"]
                station["dish"] = None
            return

        # 2. Llevando plato -> añadir ingrediente si mira un cajón
        if station_type == "drawer":

            item = station.get("item")

            if item is not None:
                self._hand["ingredients"].append(item)

            print(self._hand)

        # 3. Llevando plato -> dejarlo en superficie libre o casilla de traspaso
        elif station_type in ("free_worktop", "pass"):

            if self._hand is not None:

                if station.get("dish") is None:
                    station["dish"] = self._hand
                    self._hand = None