from dataclasses import dataclass

@dataclass
class Connection:
    zone1: str
    zone2: str
    max_link_capacity: int = 1

    def get_other(self, current_zone: str) -> str:
        """
            Helper to get the neighboring zone from this connection.
        """
        if current_zone == self.zone1:
            return self.zone2
        elif current_zone == self.zone2:
            return self.zone1
        raise ValueError(f"Zone {current_zone} is not part of this connection")
