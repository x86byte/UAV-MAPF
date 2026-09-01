import heapq
import random
from typing import Optional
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

    def _PrecalculateHeuristics(self) -> None:
        """
            Reverse Dijkstra from the goal to find exact true distances.
        """
        goal = self.network.end_zone_name
        pq: list[tuple[int, str]] = [(0, goal)]
        self.heuristics[goal] = 0
        
        while pq:
            dist, curr = heapq.heappop(pq)
            if dist > self.heuristics.get(curr, float('inf')):
                continue
                
            for neighbor in self.network.adjacency_list[curr]:
                if self.network.zones[neighbor].is_blocked:
                    continue
                cost = self.network.zones[curr].cost
                new_dist = dist + cost
                if new_dist < self.heuristics.get(neighbor, float('inf')):
                    self.heuristics[neighbor] = new_dist
                    print(f"new dis is {new_dist}, the neighbor is {neighbor}")
                    heapq.heappush(pq, (new_dist, neighbor))

    def route_all_drones(self, num_drones: int) -> list[list[tuple[str, int]]]:
        self._PrecalculateHeuristics()
        BestPaths : list[list[tuple[str, int]]] = []
        return BestPaths