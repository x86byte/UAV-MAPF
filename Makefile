mdl := UAV_MAPF._MAIN_.__main__
paths := UAV_MAPF/__pycache__ UAV_MAPF/_MAIN_/__pycache__ UAV_MAPF/PARSER/__pycache__ UAV_MAPF/Instrumentation/__pycache__ UAV_MAPF/Instrumentation/materialization/__pycache__ UAV_MAPF/Instrumentation/PathFinder/__pycache__ UAV_MAPF/Instrumentation/PathFinder/Utils/__pycache__

pp_instead_of_cc_lol := python3

run:
	$(pp_instead_of_cc_lol) -m $(mdl) MapEXAMPLES/mapexample.txt
clean:
	rm -rf $(paths)
