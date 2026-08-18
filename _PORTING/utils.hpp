#include <iostream>
#include <vector>
#include <map>
#include <algorithm>
#include <priority_queue>

using namespace std;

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
