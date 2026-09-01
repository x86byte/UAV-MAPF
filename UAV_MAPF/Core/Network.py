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