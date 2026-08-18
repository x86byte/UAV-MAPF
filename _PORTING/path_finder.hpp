#include "utils.hpp"

using VOID = void;


class ReservationTable {

};

class SpaceTimeAStar {
	Network ntwrk;
	map<string, int> heuristics;
	ReservationTable Reservation;
public:
	SpaceTimeAStar(Network network)
		: ntwrk(network) {
	}
	VOID precalculate_heuristics()
	{
		string end_zn = ntwrk.end_zone_name;
		priority_queue<pair<int, string>, vector<pair<int, string>>, greater<pair<int, string>>> pq;
		pq.push({ 0, end_zn });
		heuristics[end_zn] = 0;
		while (!pq.empty())
		{
			auto [cost, zn] = pq.top();
			pq.pop();
			if (heuristics.count(zn) && heuristics[zn] < cost)
				continue;
			for (const auto& neighbor : ntwrk.adjacency_list[zn])
			{
				if (ntwrk.zones[neighbor].is_blocked)
					continue;
				int new_cost = cost + ntwrk.zones[neighbor].cost;
				if (heuristics.find(neighbor) == heuristics.end() || new_cost < heuristics[neighbor])
				{
					heuristics[neighbor] = new_cost;
					pq.push({ new_cost, neighbor });
				}
			}
		}
	}

	VOID route_all_Drones()
	{
		precalculate_heuristics();
	}
};
