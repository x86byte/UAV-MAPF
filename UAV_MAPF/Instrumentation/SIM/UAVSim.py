from ..materialization.Network import Network

class UavSimulation:
    def __init__(self, network: Network, paths: list[list[tuple[str, int]]]) -> None:
        self.network = network
        self.paths = paths

    def run(self) -> list[str]:
        output_turns: list[str] = []
        max_turn = max((path[-1][1] for path in self.paths if path), default=0)
        
        drone_state_at_turn: dict[str, dict[int, str]] = {}
        for d_idx, path in enumerate(self.paths):
            d_id = f"D{d_idx + 1}"
            drone_state_at_turn[d_id] = {}
            for i in range(len(path)):
                zone, t = path[i]
                drone_state_at_turn[d_id][t] = zone
                if i < len(path) - 1:
                    next_zone, next_t = path[i+1]
                    if next_zone != zone and next_t - t > 1:
                        edge_name = f"{zone}-{next_zone}"
                        for transit_t in range(t + 1, next_t):
                            drone_state_at_turn[d_id][transit_t] = edge_name
        
        current_locations = {f"D{i+1}": self.network.start_zone_name for i in range(len(self.paths))}
        delivered: set[str] = set()
        
        for t in range(1, max_turn + 1):
            moves_this_turn: list[str] = []
            for d_idx in range(len(self.paths)):
                d_id = f"D{d_idx + 1}"
                if d_id in delivered:
                    continue
                    
                state_at_t = drone_state_at_turn[d_id].get(t, current_locations[d_id])
                
                if state_at_t != current_locations[d_id]:
                    moves_this_turn.append(f"{d_id}-{state_at_t}")
                    current_locations[d_id] = state_at_t
                    
                    if state_at_t == self.network.end_zone_name:
                        delivered.add(d_id)
            
            if moves_this_turn:
                output_turns.append(" ".join(moves_this_turn))
            else:
                output_turns.append("")
                
        return output_turns
