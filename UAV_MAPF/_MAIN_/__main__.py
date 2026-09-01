from ..PARSER.MParser import MapParser

def main() -> None:
	try:
		Parser = MapParser("mapexample.txt")
		Ntwrk = Parser.Parse()
	except Exception as e:
			print(e)

if __name__ == "__main__":
	main()
