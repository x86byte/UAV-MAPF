mdl := UAV_MAPF._MAIN_.__main__
paths := UAV_MAPF/__pycache__ UAV_MAPF/_MAIN_/__pycache__ UAV_MAPF/PARSER/__pycache__ UAV_MAPF/Instrumentation/__pycache__ UAV_MAPF/Instrumentation/materialization/__pycache__ UAV_MAPF/Instrumentation/PathFinder/__pycache__ UAV_MAPF/Instrumentation/PathFinder/Utils/__pycache__ UAV_MAPF/Instrumentation/SIM/__pycache__ UAV_MAPF/Instrumentation/VIS/__pycache__

pp_instead_of_cc_lol := python3

install:
	pip install flake8 mypy uv

run:
	$(pp_instead_of_cc_lol) -m $(mdl) MapEXAMPLES/mapexample.txt

debug:
	python3 -m pdb -m $(mdl) MapEXAMPLES/mapexample.txt

clean:
	rm -rf $(paths)

lint:
	flake8 .
	mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	flake8 .
	mypy . --strict

.PHONY: install run debug clean lint lint-strict