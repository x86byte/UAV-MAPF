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

    def _parse_line(line : str):
        pass