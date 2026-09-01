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
			if (z1 > z2)
				swap(z1, z2);
			return connection_reservations[{z1, z2, time}];
		}

		VOID reserve_connection(string z1, string z2, int time) {
			if (z1 > z2)
				swap(z1, z2);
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

		vector<pair<string, int>> find_path() {
			string start = ntwrk.start_zone_name;
			string goal = ntwrk.end_zone_name;
			bool start_prio = ntwrk.zones[start].is_priority;

			priority_queue<Node*, vector<Node*>, CompareNode> open_set;
			set<pair<string, int>> closed_set;
			open_set.push(new Node(start, 0, 0, heuristics[start], start_prio, nullptr));

			int max_time_limit = 5000;
			while (!open_set.empty()) {
				Node* current = open_set.top();
				open_set.pop();

				if (current->time > max_time_limit)
					continue;

				if (current->zone_name == goal) {
					vector<pair<string, int>> path;
					Node* curr = current;
					while (curr != nullptr) {
						path.push_back({curr->zone_name, curr->time});
						curr = curr->parent;
					}
					reverse(path.begin(), path.end());
					return path;
				}

				pair<string, int> state = {current->zone_name, current->time};
				if (closed_set.count(state))
					continue;
				closed_set.insert(state);

				int wait_time = current->time + 1;
				Zone curr_zone_obj = ntwrk.zones[current->zone_name];
				bool can_wait = true;
				if (curr_zone_obj.max_drones < 999999)
					if (Reservation.get_zone_occupancy(current->zone_name, wait_time) >= curr_zone_obj.max_drones)
						can_wait = false;
				if (can_wait)
					open_set.push(new Node(current->zone_name, wait_time, current->g_cost + 1, heuristics[current->zone_name], curr_zone_obj.is_priority, current));

				for (string neighbor_name : ntwrk.adjacency_list[current->zone_name]) {
					Zone neighbor_zone = ntwrk.zones[neighbor_name];
					if (neighbor_zone.is_blocked)
						continue;

					int cost = neighbor_zone.cost;
					int arrival_time = current->time + cost;
					string z1 = current->zone_name;
					string z2 = neighbor_name;
					if (z1 > z2) swap(z1, z2);
					int edge_capacity = ntwrk.Connections[{z1, z2}].max_link_cap;

					bool can_transit = true;
					for (int t = current->time; t < arrival_time; t++)
						if (Reservation.get_connection_occupancy(current->zone_name, neighbor_name, t) >= edge_capacity) {
							can_transit = false;
							break;
						}
					if (!can_transit)
						continue;

					if (neighbor_zone.max_drones < 999999)
						if (Reservation.get_zone_occupancy(neighbor_name, arrival_time) >= neighbor_zone.max_drones)
							continue;
					open_set.push(new Node(neighbor_name, arrival_time, current->g_cost + cost, heuristics[neighbor_name], neighbor_zone.is_priority, current));
				}
			}
			return {};
		}

		VOID book_path(const vector<pair<string, int>>& path) {
			for (size_t i = 0; i < path.size(); i++) {
				string zone = path[i].first;
				int time = path[i].second;

				if (zone != ntwrk.start_zone_name && zone != ntwrk.end_zone_name)
					Reservation.reserve_zone(zone, time);

				if (i < path.size() - 1) {
					string next_zone = path[i+1].first;
					int next_time = path[i+1].second;
					if (zone != next_zone)
						for (int t = time; t < next_time; t++)
							Reservation.reserve_connection(zone, next_zone, t);
				}
			}
		}

		vector<vector<pair<string, int>>> try_routing(int num_drones) {
			vector<vector<pair<string, int>>> paths;
			for (int i = 0; i < num_drones; i++) {
				vector<pair<string, int>> path = find_path();
				if (path.empty())
					return {};
				book_path(path);
				paths.push_back(path);
			}
			return paths;
		}

		vector<vector<pair<string, int>>> route_all_Drones(int num_drones)
		{
			precalculate_heuristics();
			vector<vector<pair<string, int>>> best_paths;
			int best_makespan = 999999;
			
			for (int i = 0; i < 25; i++) {
				Reservation = ReservationTable();
				auto paths = try_routing(num_drones);
				
				if (!paths.empty()) {
					int makespan = 0;
					for (auto& p : paths)
						if (p.back().second > makespan)
							makespan = p.back().second;
					if (makespan < best_makespan) {
						best_makespan = makespan;
						best_paths = paths;
					}
				}
			}
			return best_paths;
		}
};
