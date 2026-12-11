class ChefActions:
    @staticmethod
    def normalize_ingredient(item):
        if isinstance(item, dict):
            name = item.get("name", "").lower()
            chopped = item.get("chopped", False)
            cooked = item.get("cooked", False)
        else:
            name = str(item).lower()
            chopped = name.startswith("chopped ")
            cooked = name.startswith("cooked ")

            if chopped:
                name = name.removeprefix("chopped ")
            elif cooked:
                name = name.removeprefix("cooked ")

        if name in ("egg", "eggs"):
            name = "egg"

        return name, chopped, cooked

    @classmethod
    def act(cls, chef, board):
        col, row = chef.facing_cell()

        if not (0 <= col < 12 and 0 <= row < 9):
            return

        station = board.stations.get((col, row))

        if station is None:
            return

        station_type = station.get("type")

        # Empty hand
        if chef.hand is None:
            if station_type == "plates":
                if chef is board.chef2:
                    chef.hand = {
                        "type": "dish",
                        "ingredients": [],
                    }
                return

            if station.get("dish") is not None:
                chef.hand = station["dish"]
                station["dish"] = None
            return

        if not isinstance(chef.hand, dict):
            return

        if chef.hand.get("type") != "dish":
            return

        ingredients = chef.hand.setdefault("ingredients", [])

        # Worktop/pass
        if station_type in ("free_worktop", "pass"):
            if station.get("dish") is None:
                station["dish"] = chef.hand
                chef.hand = None
            return

        # Drawer
        if station_type == "drawer":
            if ingredients:
                return

            item_name = station.get("item")

            if item_name is not None:
                ingredients.append({
                    "name": item_name.lower(),
                    "chopped": False,
                    "cooked": False,
                })
                chef.hand.pop("prepared", None)
            return

        # Bin
        if station_type == "bin":
            ingredients.clear()
            chef.hand.pop("prepared", None)
            return

        # Delivery
        if station_type == "delivery":
            if chef is board.chef1:
                board.deliver(chef.hand)

            ingredients.clear()
            chef.hand.pop("prepared", None)
            return

        # Chopping board
        if station_type == "chopping_board":
            for item in ingredients:
                if isinstance(item, dict):
                    name = item.get("name", "").lower()

                    if name in ("tomato", "potato", "onion", "chorizo"):
                        item["chopped"] = True
                        item["cooked"] = False

            chef.hand.pop("prepared", None)
            return

        # Blender
        cls.blender(chef, station)
        if station_type == "blender":
            return

        # Pan
        cls.pan(chef, station)
        if station_type == "pan":
            return

    @classmethod
    def blender(cls, chef, station):
        blender_contents = station.setdefault("content", [])

        if not isinstance(blender_contents, list):
            if blender_contents is None:
                blender_contents = []
            else:
                blender_contents = [blender_contents]
            station["content"] = blender_contents

        ingredients = chef.hand.setdefault("ingredients", [])

        # Add exactly one chopped tomato or onion.
        if ingredients:
            if len(ingredients) != 1:
                return

            item = ingredients[0]
            name, is_chopped, _ = cls.normalize_ingredient(item)

            if name not in ("tomato", "onion"):
                return

            if not is_chopped:
                return

            existing_names = {
                cls.normalize_ingredient(blender_item)[0]
                for blender_item in blender_contents
            }

            if name in existing_names:
                return

            blender_contents.append(
                item.copy()
                if isinstance(item, dict)
                else item
            )
            ingredients.clear()
            chef.hand.pop("prepared", None)
            return

        # Empty dish: blend tomato and onion into gazpacho.
        names = [
            cls.normalize_ingredient(item)[0]
            for item in blender_contents
        ]

        if len(names) == 2 and set(names) == {"tomato", "onion"}:
            blender_contents.clear()
            ingredients.append({
                "name": "gazpacho",
                "chopped": True,
                "cooked": True,
                "blended": True,
            })
            chef.hand["prepared"] = "gazpacho"

    @classmethod
    def pan(cls, chef, station):
        pan_contents = station.setdefault("content", [])

        if not isinstance(pan_contents, list):
            pan_contents = []
            station["content"] = pan_contents

        ingredients = chef.hand.setdefault("ingredients", [])

        # Add exactly one supported ingredient.
        if ingredients:
            if len(ingredients) != 1:
                return

            item = ingredients[0]
            name, is_chopped, _ = cls.normalize_ingredient(item)

            if name not in ("potato", "onion", "egg", "chorizo"):
                return

            pan_names = {
                cls.normalize_ingredient(pan_item)[0]
                for pan_item in pan_contents
            }

            if name in pan_names:
                return

            pan_contents.append(
                item.copy()
                if isinstance(item, dict)
                else item
            )
            ingredients.clear()
            chef.hand.pop("prepared", None)
            return

        if not pan_contents:
            return

        names = []
        chopped_names = set()

        for pan_item in pan_contents:
            name, is_chopped, _ = cls.normalize_ingredient(pan_item)
            names.append(name)

            if is_chopped:
                chopped_names.add(name)

        name_set = set(names)
        result = None

        if (
            len(names) == 3
            and name_set == {"potato", "onion", "egg"}
            and {"potato", "onion"} <= chopped_names
        ):
            result = "tortilla"

        elif (
            len(names) == 3
            and name_set == {"potato", "egg", "chorizo"}
            and {"potato", "chorizo"} <= chopped_names
        ):
            result = "eggs_chorizo"

        if result is not None:
            pan_contents.clear()
            ingredients.append({
                "name": result,
                "chopped": True,
                "cooked": True,
            })
            chef.hand["prepared"] = result
        else:
            item = pan_contents.pop(0)

            if isinstance(item, dict):
                cooked_item = item.copy()
                cooked_item["cooked"] = True
                ingredients.append(cooked_item)
            else:
                name, is_chopped, _ = cls.normalize_ingredient(item)
                ingredients.append({
                    "name": name,
                    "chopped": is_chopped,
                    "cooked": True,
                })

            chef.hand.pop("prepared", None)
