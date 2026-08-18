#include "utils.hpp"

using VOID = void;


class SpaceTimeAStar {
	Network ntwrk;
	pair<string, int> heuristics;
public:
	VOID precalculate_heuristics()
	{
		priority_queue<pair<int, string>, vector<pair<int, string>>, greater<pair<int, string>>> pq;
		if (pq.empty())
			return;
	}
};
