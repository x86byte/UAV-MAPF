import re
from ..Core.Zone import Zone
from ..Core.Connections import Connection
from ..Core.Network import Network


class ParseError(Exception):
        pass

class MapParser:
    def __init__(self, Map_Path: str):
        self.Map_Path = Map_Path
        self.network = Network()
