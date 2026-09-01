import sys
import argparse
from ..PARSER.MParser import MapParser
from ..Instrumentation.PathFinder.SpaceTimeA_STAR import SpaceTimeAStar
from ..Instrumentation.SIM.UAVSim import UavSimulation
from ..Instrumentation.VIS.termBased import TerminalVis

def MapPathGetter() -> str:
	try:
		ArgParser = argparse.ArgumentParser(description="UAV-MAPF Drone Router")
		ArgParser.add_argument("MapPath", help="Path to the map file")
		Args = ArgParser.parse_args()
	except Exception as e:
		print(e)
	if not Args.MapPath:
		raise("you should give the UAV-MAPF a valid map path")
	return Args.MapPath

def main() -> None:
	try:
		Parser = MapParser(MapPathGetter())
		Ntwrk = Parser.Parse()
		AStare_OBJ = SpaceTimeAStar(Ntwrk)
		AllPaths = AStare_OBJ.route_all_drones(Ntwrk.total_drones)
		UAVSim = UavSimulation(Ntwrk, AllPaths)
		Turns = UAVSim.run()
		TerminalVis.DisplayTurns(Turns)
		print("Raw Output Format:")
		for t in Turns:
			if t:
				print(t)
	except Exception as e:
			print(e)

if __name__ == "__main__":
	main()
