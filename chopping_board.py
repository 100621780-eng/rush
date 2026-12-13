class ChoppingBoardStation:
    @classmethod
    def act(cls, chef, station, board):
        if chef.hand is None:
            return False

        if not isinstance(chef.hand, dict):
            return True

        if chef.hand.get("type") != "dish":
            return True

        ingredients = chef.hand.setdefault("ingredients", [])
        if not isinstance(ingredients, list):
            ingredients = []
            chef.hand["ingredients"] = ingredients

        chopable = {"tomato", "potato", "onion", "chorizo"}

        for item in ingredients:
            if not isinstance(item, dict):
                continue

            name = str(item.get("name", "")).strip().lower()
            if name in chopable:
                item["chopped"] = True
                item["cooked"] = False

        chef.hand.pop("prepared", None)
        return True