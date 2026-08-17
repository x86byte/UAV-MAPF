#include <iostream>
#include <vector>
#include <map>
#include <algorithm>


using namespace std;

struct Zone {
	string name;
	int cost;
	int max_drones;
};


class Network {
	map<string, Zone>		zones;
	map<string, vector<string>>	adjacency_list;
	string 				start_zone_name;
	string				end_zone_name;
};
