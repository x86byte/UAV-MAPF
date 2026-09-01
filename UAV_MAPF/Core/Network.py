from .Zone import Zone
from .Connections import Connection

class Network:
    def __init__(self) -> None:
        self.zones: dict[str, Zone] = {}
        # Connections indexed by a sorted tuple of the two zone names
        self.connections: dict[tuple[str, str], Connection] = {}
        # Adjacency list for fast neighbor lookups during pathfinding
        self.adjacency_list: dict[str, list[str]] = {}
        
        self.start_zone_name: str = ""
        self.end_zone_name: str = ""
        self.total_drones: int = 0

    def add_zone(self, zone: Zone) -> None:
        self.zones[zone.name] = zone
        self.adjacency_list[zone.name] = []

    def add_connection(self, conn: Connection) -> None:
        self.adjacency_list[conn.zone1].append(conn.zone2)
        self.adjacency_list[conn.zone2].append(conn.zone1)
        
        # Sort names alphabetically so (A, B) is the same key as (B, A)
        edge_key = tuple(sorted([conn.zone1, conn.zone2]))
        # We enforce a 2-tuple of strings for the key
        self.connections[(edge_key[0], edge_key[1])] = conn

    def get_start_zone(self) -> Zone:
        return self.zones[self.start_zone_name]

    def get_end_zone(self) -> Zone:
        return self.zones[self.end_zone_name]
