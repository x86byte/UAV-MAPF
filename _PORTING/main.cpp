#include "path_finder.hpp"
#include <print>

int main()
{
	//SpaceTimeAStar pathFinder;
	Network ntwrk;
	ntwrk.zones["zone1"]  = {"zone1", 1, 99999, false, false};
	print("zone name {} \n", ntwrk.zones["zone1"].name);
	return 0;
};
