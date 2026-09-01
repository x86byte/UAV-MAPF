from ..PARSER.MParser import MapParser
from ..Instrumentation.PathFinder.SpaceTimeA_STAR import SpaceTimeAStar

def main() -> None:
	try:
		Parser = MapParser("mapexample.txt")
		Ntwrk = Parser.Parse()
		SpaceTimeAStar(Ntwrk)
	except Exception as e:
			print(e)

if __name__ == "__main__":
	main()
