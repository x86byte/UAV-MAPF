#include "../PathFinder.hpp"
#include <print>

int main()
{
	Network ntwrk;
	ntwrk.start_zone_name = "start";
	ntwrk.end_zone_name = "goal";

	ntwrk.zones["start"] = {"start", 1, 999999, false, false};
	ntwrk.zones["goal"] = {"goal", 1, 999999, false, false};
	ntwrk.zones["mid1"] = {"mid1", 1, 1, false, false};
	ntwrk.zones["mid2"] = {"mid2", 1, 1, false, false};

	ntwrk.adjacency_list["start"] = {"mid1", "mid2"};
	ntwrk.adjacency_list["mid1"] = {"start", "goal"};
	ntwrk.adjacency_list["mid2"] = {"start", "goal"};
	ntwrk.adjacency_list["goal"] = {"mid1", "mid2"};

	ntwrk.Connections[{"mid1", "start"}] = {"mid1", "start", 1};
	ntwrk.Connections[{"mid2", "start"}] = {"mid2", "start", 1};
	ntwrk.Connections[{"goal", "mid1"}] = {"goal", "mid1", 1};
	ntwrk.Connections[{"goal", "mid2"}] = {"goal", "mid2", 1};

	SpaceTimeAStar pathFinder(ntwrk);
	auto paths = pathFinder.route_all_Drones(3);

	for (size_t i = 0; i < paths.size(); i++) {
		cout << "Drone " << i + 1 << ": ";
		for (auto& step : paths[i]) {
			cout << "{" << step.first << ", " << step.second << "} ";
		}
		cout << "\n";
	}

	return 0;
};
