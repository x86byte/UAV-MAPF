class ReservationTable:
    def __init__(self) -> None:
        self.zone_reservations: dict[tuple[str, int], int] = {}
        self.connection_reservations: dict[tuple[tuple[str, str], int], int] = {}

    def get_zone_occupancy(self, zone_name: str, time: int) -> int:
        return self.zone_reservations.get((zone_name, time), 0)

    def reserve_zone(self, zone_name: str, time: int) -> None:
        key = (zone_name, time)
        self.zone_reservations[key] = self.zone_reservations.get(key, 0) + 1

    def get_connection_occupancy(self, zone1: str, zone2: str, time: int) -> int:
        edge_key = tuple(sorted([zone1, zone2]))
        key = (str(edge_key[0]), str(edge_key[1]))
        return self.connection_reservations.get((key, time), 0)

    def reserve_connection(self, zone1: str, zone2: str, time: int) -> None:
        edge_key = tuple(sorted([zone1, zone2]))
        key = (str(edge_key[0]), str(edge_key[1]))
        full_key = (key, time)
        self.connection_reservations[full_key] = self.connection_reservations.get(full_key, 0) + 1