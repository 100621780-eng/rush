from stations_init import STATION_CLASSES


class ChefActions:
    @classmethod
    def act(cls, chef, board):
        col, row = chef.facing_cell()

        if not (0 <= col < 12 and 0 <= row < 9):
            return

        station = board.stations.get((col, row))
        if not isinstance(station, dict):
            return

        station_type = station.get("type")
        station_class = STATION_CLASSES.get(station_type)
        if station_class is None:
            return

        station_class.act(chef, station, board)