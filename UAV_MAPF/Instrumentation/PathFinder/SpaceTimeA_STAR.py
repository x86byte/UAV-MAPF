import heapq
import random
from typing import Optional
from .Utils.ReservationTable import ReservationTable
from ..materialization.Network import Network

class Node:
    """
        Represents a state in the Space-Time A* search.
    """
    def __init__(self, zone_name: str, time: int, g_cost: int, h_cost: int, is_priority: bool, parent: Optional['Node'] = None) -> None:
        self.zone_name = zone_name
        self.time = time
        self.g_cost = g_cost
        self.f_cost = g_cost + h_cost
        self.is_priority = is_priority
        self.parent = parent
        
        # Random noise to break ties. 
        # This naturally scatters drones across equally fast paths,
        # preventing them from bottlenecking in the same corridors.
        self.rand_tiebreaker = random.random()

    def __lt__(self, other: 'Node') -> bool:
        if self.f_cost == other.f_cost:
            if self.is_priority != other.is_priority:
                return self.is_priority > other.is_priority # True > False
            if self.g_cost == other.g_cost:
                return self.rand_tiebreaker < other.rand_tiebreaker
            return self.g_cost > other.g_cost # Prefer exploring deeper nodes
        return self.f_cost < other.f_cost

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
                    heapq.heappush(pq, (new_dist, neighbor))

    def route_all_drones(self, num_drones: int) -> list[list[tuple[str, int]]]:
        self._PrecalculateHeuristics()
        BestPaths : list[list[tuple[str, int]]] = []
        best_makespan = float('inf')
        
        # Run the simulation multiple times. Because of the random tie-breaker,
        # each run will naturally find a slightly different traffic distribution.
        # We keep the one that finishes in the fewest total turns!
        for _ in range(25): 
            self.reservations = ReservationTable() # Reset traffic
            paths = self._try_routing(num_drones)
            
            if paths:
                makespan = max(p[-1][1] for p in paths)
                if makespan < best_makespan:
                    best_makespan = makespan
                    BestPaths = paths

        if not BestPaths:
            raise ValueError("Could not find a valid routing for all drones.")
            
        return BestPaths

    def _try_routing(self, num_drones: int) -> Optional[list[list[tuple[str, int]]]]:
        """
            Routes drones one by one, filling up the Reservation Table.
        """
        paths: list[list[tuple[str, int]]] = []
        for _ in range(num_drones):
            path = self._find_path()
            if not path:
                return None
            self._book_path(path)
            paths.append(path)
        return paths

    def _find_path(self) -> Optional[list[tuple[str, int]]]:
        start = self.network.start_zone_name
        goal = self.network.end_zone_name
        start_is_prio = self.network.zones[start].zone_type == "priority"

        open_set: list[Node] = []
        closed_set: set[tuple[str, int]] = set()

        heapq.heappush(open_set, Node(start, 0, 0, self.heuristics.get(start, 0), start_is_prio))

        while open_set:
            current = heapq.heappop(open_set)

            if current.time > 5000: # Failsafe limit
                continue

            # Check if reached Goal
            if current.zone_name == goal:
                path: list[tuple[str, int]] = []
                curr: Optional[Node] = current
                while curr:
                    path.append((curr.zone_name, curr.time))
                    curr = curr.parent
                path.reverse()
                return path

            state = (current.zone_name, current.time)
            if state in closed_set:
                continue
            closed_set.add(state)

            # Action 1: Wait in place
            wait_time = current.time + 1
            current_zone_obj = self.network.zones[current.zone_name]
            
            can_wait = True
            if current_zone_obj.max_drones < 999999: 
                if self.reservations.get_zone_occupancy(current.zone_name, wait_time) >= current_zone_obj.max_drones:
                    can_wait = False
            
            if can_wait:
                heapq.heappush(open_set, Node(current.zone_name, wait_time, current.g_cost + 1, self.heuristics.get(current.zone_name, 0), current_zone_obj.zone_type == "priority", current))

            # Action 2: Move to adjacent zone
            for neighbor_name in self.network.adjacency_list[current.zone_name]:
                neighbor_zone = self.network.zones[neighbor_name]
                if neighbor_zone.is_blocked:
                    continue

                cost = neighbor_zone.cost
                arrival_time = current.time + cost

                # Check edge capacity
                edge_key = tuple(sorted([current.zone_name, neighbor_name]))
                edge_capacity = self.network.connections[(edge_key[0], edge_key[1])].max_link_capacity
                
                can_transit = True
                for t in range(current.time, arrival_time):
                    if self.reservations.get_connection_occupancy(current.zone_name, neighbor_name, t) >= edge_capacity:
                        can_transit = False
                        break
                if not can_transit:
                    continue

                # Check destination capacity
                if neighbor_zone.max_drones < 999999:
                    if self.reservations.get_zone_occupancy(neighbor_name, arrival_time) >= neighbor_zone.max_drones:
                        continue

                neighbor_node = Node(neighbor_name, arrival_time, current.g_cost + cost, self.heuristics.get(neighbor_name, 0), neighbor_zone.zone_type == "priority", current)
                heapq.heappush(open_set, neighbor_node)

        return None


    def _book_path(self, path: list[tuple[str, int]]) -> None:
        """
            Saves the path into the reservation table so future drones don't crash into it.
        """
        for i in range(len(path)):
            zone, time = path[i]
            if zone not in [self.network.start_zone_name, self.network.end_zone_name]:
                self.reservations.reserve_zone(zone, time)
            
            if i < len(path) - 1:
                next_zone, next_time = path[i+1]
                if zone != next_zone:
                    for t in range(time, next_time):
                        self.reservations.reserve_connection(zone, next_zone, t)
