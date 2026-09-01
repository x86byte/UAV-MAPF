#include <iostream>
#include <vector>
#include <map>
#include <algorithm>
#include <queue>
#include <set>

using namespace std;


typedef priority_queue<pair<int, string>, vector<pair<int, string>>, greater<pair<int, string>>> pq_greater;

struct Zone
{
	string	name;
	int		cost;
	int	max_drones;
	bool	is_blocked;
	bool	is_priority;
};

struct Connection {
	string	z1, z2;
	int		max_link_cap;
};

struct Network {
	map<string, Zone>						zones;
	map<string, vector<string>>				adjacency_list;
	map<pair<string, string>, Connection>	Connections;
	string 									start_zone_name;
	string									end_zone_name;
};

struct Node {
	string zone_name;
	int time;
	int g_cost;
	int f_cost;
	bool is_priority;
	Node* parent;
	double rand_tiebreaker;

	Node(string z, int t, int g, int h, bool prio, Node* p) 
		: zone_name(z), time(t), g_cost(g), f_cost(g + h), is_priority(prio), parent(p) {
		rand_tiebreaker = ((double) rand() / (RAND_MAX));
	}
};

struct CompareNode {
	bool operator()(const Node* a, const Node* b) const {
		if (a->f_cost == b->f_cost) {
			if (a->is_priority != b->is_priority)
				return a->is_priority < b->is_priority;
			if (a->g_cost == b->g_cost)
				return a->rand_tiebreaker > b->rand_tiebreaker;
			return a->g_cost < b->g_cost;
		}
		return a->f_cost > b->f_cost;
	}
};
