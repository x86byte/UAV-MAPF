from dataclasses import dataclass

@dataclass
class Zone:
    name: str
    x: int
    y: int
    zone_type: str = "normal"  # normal, restricted, priority, blocked
    max_drones: int = 1
    
    @property
    def cost(self) -> int:
        """
            Returns the cost in turns to enter this zone.
        """
        if self.zone_type == "restricted":
            return 2
        return 1

    @property
    def is_blocked(self) -> bool:
        """
            Returns True if the zone cannot be entered.
        """
        return self.zone_type == "blocked"
