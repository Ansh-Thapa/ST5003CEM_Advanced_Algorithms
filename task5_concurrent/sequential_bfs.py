# Sequential BFS (Breadth-First Search) - baseline for comparison.
# Explores the graph level by level from a source city, computing the
# minimum number of hops (not weighted distance) to every reachable city.

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "task2_graph_algorithms"))

from graph import Graph


def sequential_bfs(graph, source):
    distances = {source: 0}
    frontier = [source]

    while frontier:
        next_frontier = []
        for city_id in frontier:
            for neighbor_id, weight in graph.get_neighbors(city_id):
                if neighbor_id not in distances:
                    distances[neighbor_id] = distances[city_id] + 1
                    next_frontier.append(neighbor_id)
        frontier = next_frontier

    return distances


if __name__ == "__main__":
    g = Graph(directed=True)
    g.add_road(1, 2, 1)
    g.add_road(1, 3, 1)
    g.add_road(2, 4, 1)
    g.add_road(3, 4, 1)
    g.add_road(4, 5, 1)

    distances = sequential_bfs(g, source=1)
    print("Hop distances from city 1:")
    for city_id in sorted(distances):
        print(f"  City {city_id}: {distances[city_id]} hops")