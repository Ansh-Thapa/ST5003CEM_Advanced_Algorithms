# Bellman-Ford Algorithm - like Dijkstra, but:
#   - Works even with NEGATIVE weights (Dijkstra does not).
#   - Can DETECT negative cycles (a loop of roads that keeps reducing
#     total distance forever - meaning "shortest path" isn't even
#     defined, since you could loop forever to make it smaller).
#
# How it works:
#   1. Start with source distance 0, everyone else infinity.
#   2. Repeat V-1 times: go through every road, and if using that road
#      gives a shorter path, update it. (V = number of cities)
#   3. After V-1 rounds, do ONE more pass: if anything can STILL be
#      improved, that means there's a negative cycle.
#
# Time complexity: O(V * E) - much slower than Dijkstra's O((V+E) log V),
# but needed when negative weights are possible.
# Space complexity: O(V).

from graph import Graph


def bellman_ford(graph, source):
    distances = {city_id: float("inf") for city_id in graph.get_all_cities()}
    distances[source] = 0

    previous = {city_id: None for city_id in graph.get_all_cities()}

    all_roads = graph.get_all_roads()
    num_cities = graph.num_cities()

    # relax every road, V-1 times
    for _ in range(num_cities - 1):
        for from_id, to_id, weight in all_roads:
            if distances[from_id] == float("inf"):
                continue  # can't improve anything through an unreachable city
            if distances[from_id] + weight < distances[to_id]:
                distances[to_id] = distances[from_id] + weight
                previous[to_id] = from_id

    # one more pass: if anything still improves, there's a negative cycle
    has_negative_cycle = False
    for from_id, to_id, weight in all_roads:
        if distances[from_id] == float("inf"):
            continue
        if distances[from_id] + weight < distances[to_id]:
            has_negative_cycle = True
            break

    return distances, previous, has_negative_cycle


# Runs only when you execute this file directly:
# python task2_graph_algorithms\bellman_ford.py
if __name__ == "__main__":
    print("Test 1: normal graph with a negative weight (but no negative cycle)")
    g = Graph(directed=True)
    g.add_road(1, 2, 4)
    g.add_road(1, 3, 5)
    g.add_road(2, 3, -3)  # negative weight - Dijkstra would get this WRONG
    g.add_road(3, 4, 2)

    distances, previous, has_cycle = bellman_ford(g, source=1)
    print("Distances:", distances)
    print("Negative cycle detected:", has_cycle)

    print("\nTest 2: graph WITH a negative cycle")
    g2 = Graph(directed=True)
    g2.add_road(1, 2, 1)
    g2.add_road(2, 3, -1)
    g2.add_road(3, 1, -1)  # 1 -> 2 -> 3 -> 1 = 1 - 1 - 1 = -1, keeps looping and shrinking

    distances2, previous2, has_cycle2 = bellman_ford(g2, source=1)
    print("Negative cycle detected:", has_cycle2)