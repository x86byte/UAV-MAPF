import re
from ..Core.Zone import Zone
from ..Core.Connections import Connection
from ..Core.Network import Network


class ParseError(Exception):
        pass

class MapParser:
    """
        Reads a .txt map file and builds the Network graph for the algorithm.
    """
    def __init__(self, Map_Path: str):
        self.Map_Path = Map_Path
        self.network = Network()

    def Parse(self) -> Network:
        with open(self.Map_Path, 'r', encoding='utf-8') as f:
            for line_number, line in enumerate(f, start=1):
                try:
                    self._parse_line(line)
                except Exception as e:
                    raise ParserError(f"Error on line {line_number}: {str(e)}")
        
        # Final validation after reading the whole file
        if not self.network.start_zone_name:
            raise ParserError("Missing start_hub")
        if not self.network.end_zone_name:
            raise ParserError("Missing end_hub")
        if self.network.total_drones <= 0:
            raise ParserError("Invalid or missing nb_drones")

        return self.network

    def _parse_line(self, line: str) -> None:
        # Strip comments
        line = line.split('#')[0].strip()
        if not line:
            return

        if line.startswith('nb_drones:'):
            val = line.split(':', 1)[1].strip()
            if not val.isdigit() or int(val) <= 0:
                raise ValueError("nb_drones must be a positive integer")
            self.network.total_drones = int(val)
        
        elif line.startswith('start_hub:') or line.startswith('end_hub:') or line.startswith('hub:'):
            self._parse_zone(line)
            
        elif line.startswith('connection:'):
            self._parse_connection(line)
        else:
            raise ValueError(f"Unknown line format: {line}")

    def _extract_metadata(self, line: str) -> tuple[str, dict[str, str]]:
        """
            Extracts the metadata from brackets e.g., [zone=normal color=red].
        """
        match = re.search(r'\[(.*?)\]', line)
        metadata = {}
        if match:
            meta_str = match.group(1)
            # Remove the bracket part from the line
            line = line[:match.start()] + line[match.end():]
            
            parts = meta_str.split()
            for part in parts:
                if '=' in part:
                    k, v = part.split('=', 1)
                    # Reminder : ill fix the k later, parsing issues...
                    metadata[k] = v
        return line.strip(), metadata

    def _parse_connection(self, line: str) -> None:
        _, rest = line.split(':', 1)
        rest, metadata = self._extract_metadata(rest)
        
        if '-' not in rest:
            raise ValueError("Connection must use name1-name2 syntax")
            
        parts = rest.split('-', 1)
        zone1, zone2 = parts[0].strip(), parts[1].strip()
        
        if zone1 not in self.network.zones or zone2 not in self.network.zones:
            raise ValueError(f"Connection references undefined zones: {zone1} or {zone2}")
            
        edge_key = tuple(sorted([zone1, zone2]))
        if (edge_key[0], edge_key[1]) in self.network.connections:
            raise ValueError("Duplicate connection defined")
            
        max_link_capacity_str = metadata.get('max_link_capacity', '1')
        if not max_link_capacity_str.isdigit() or int(max_link_capacity_str) <= 0:
            raise ValueError("max_link_capacity must be a positive integer")
            
        conn = Connection(zone1=zone1, zone2=zone2, max_link_capacity=int(max_link_capacity_str))
        self.network.add_connection(conn)
