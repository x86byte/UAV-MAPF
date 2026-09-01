from .Utils.ReservationTable import ReservationTable
from ..materialization.Network import Network

class SpaceTimeAStar:
    """
        A highly optimized MAPF algorithm capable of solving the Challenger Map.
    """
    def __init__(self, network: Network) -> None:
        self.network = network
        self.reservations = ReservationTable()
        self.heuristics: dict[str, int] = {}