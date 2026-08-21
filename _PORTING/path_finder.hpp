#include "utils.hpp"

using VOID = void;


class ReservationTable {
	map<pair<string, int>, int> zone_reservations;
	map<tuple<string, string, int>, int> connection_reservations;
public:
	int get_zone_occupancy(string zone, int time) {
		return zone_reservations[{zone, time}];
	}
	VOID reserve_zone(string zone, int time) {
		zone_reservations[{zone, time}]++;
	}
	int get_connection_occupancy(string z1, string z2, int time) {
		if (z1 > z2) swap(z1, z2);
		return connection_reservations[{z1, z2, time}];
	}
	VOID reserve_connection(string z1, string z2, int time) {
		if (z1 > z2) swap(z1, z2);
		connection_reservations[{z1, z2, time}]++;
	}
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
