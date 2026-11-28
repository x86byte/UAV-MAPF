# UAV-MAPF

## Overview

UAV-MAPF is a Multi-Agent Path Finding (MAPF) system designed to route multiple Unmanned Aerial Vehicles (UAVs) through shared zone-based network topologies without collisions or deadlocks.

The framework resolves multi-drone routing conflicts by satisfying both vertex and edge capacity constraints over discrete time steps:
- Dynamic zone capacity limits (maximum concurrent drones allowed in a zone at time `t`).
- Transit corridor link capacities (edge capacity constraints between zones during traversal).
- Zone traversing delays and costs.
- Turn-by-turn traffic coordination from designated start zones to destination zones.


<img width="474" height="348" alt="image" src="https://github.com/user-attachments/assets/cf6acffc-f3ab-4395-8375-4c16b8de4272" />


## Algorithm

The core pathfinding engine uses Prioritized Space-Time A* (Time-Extended A*) coupled with a Global Reservation Table and randomized restart optimization:

1. Exact Distance Heuristics:
   - Uses reverse Dijkstra from the goal zone across the spatial topology to precalculate admissible, consistent shortest-path heuristics for all zones.

2. State-Space Search:
   - Search states are defined in space-time as `(zone, time)`.
   - Permissible transitions from state `(zone, t)` include waiting in place `(zone, t + 1)` and transitioning to adjacent zones `(neighbor, t + travel_cost)`.

3. Collision Avoidance via Reservation Table:
   - Agents are planned sequentially.
   - When a drone is successfully routed, its path reserves space-time vertices (zone occupancy at time `t`) and space-time edges (link transit occupancy across the traversal duration `[t, t + travel_cost]`).
   - Subsequent agents plan around existing reservations, preventing vertex collisions and edge congestion.

4. Tie-Breaking and Makespan Minimization:
   - Priority queue expansion prioritizes lower `f = g + h`, deep exploration, and uses randomized tie-breaking on equivalent-cost expansions.
   - The router runs iterative restarts over the multi-agent planning sequence with independent tie-break profiles, selecting the solution that minimizes the overall makespan (earliest completion time for all agents).

## C++ Implementation

A native C++ port of the pathfinding engine is available in `_PORTING/`. It re-implements the Space-Time A* solver and reservation mechanics to deliver significantly faster execution times and reduced memory overhead for large topologies and high drone counts.
