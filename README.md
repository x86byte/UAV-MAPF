# UAV-MAPF

## Overview

UAV-MAPF is a Multi-Agent Path Finding (MAPF) system designed to route multiple Unmanned Aerial Vehicles (UAVs) through shared zone-based network topologies without collisions or deadlocks.

The framework resolves multi-drone routing conflicts by satisfying both vertex and edge capacity constraints over discrete time steps:
- Dynamic zone capacity limits (maximum concurrent drones allowed in a zone at time `t`).
- Transit corridor link capacities (edge capacity constraints between zones during traversal).
- Zone traversing delays and costs.
- Turn-by-turn traffic coordination from designated start zones to destination zones.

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

<p align="center">
  <img width="474" height="348" alt="UAV Path Coordination Example" src="https://github.com/user-attachments/assets/cf6acffc-f3ab-4395-8375-4c16b8de4272" />
</p>

### Multi-UAV Coordination Example

The diagram above illustrates how the algorithm resolves routing for four UAVs departing from the same Base toward a shared Destination:

- Drone 1 (Path p1): Plans first against an empty reservation table, taking the optimal direct corridor through waypoints 1, 2, and 3. Its schedule reserves these zones and corridors at specific time intervals.
- Drone 2 (Path p2): Explores space-time nodes under the remaining capacity constraints. Because key sections of corridor 1 are occupied at those time slots, the A* search diverts Drone 2 through waypoints 4, 5, and 6 or schedules wait states to maintain safe separation.
- Drones 3 & 4 (Paths p3 and p4): As the reservation table accumulates temporal bookings, subsequent searches are forced to fan out into alternative spatial routes (through waypoints 7, 8 and 9, 10, 11).
- Conflict Resolution: Drones never share a zone beyond its maximum capacity at any given tick `t`, nor do they traverse a shared link if it violates link transit limits. Randomized tie-breaking scatters drones across alternative paths, and multi-iteration restarts select the path set that finishes in the minimum overall makespan.

## C++ Implementation

A native C++ port of the pathfinding engine is available in `_PORTING/`. It re-implements the Space-Time A* solver and reservation mechanics to deliver significantly faster execution times and reduced memory overhead for large topologies and high drone counts.
