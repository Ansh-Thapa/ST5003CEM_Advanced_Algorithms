# Dijkstra's Algorithm - finds the shortest distance from one starting
# city to every other city in the graph.
#
# Only works correctly with NON-NEGATIVE weights (no negative distances).
# If negative weights are needed, use Bellman-Ford instead (next file).
#
# How it works:
#   1. Start at the source city with distance 0, every other city
#      starts at "infinity" (unknown).
#   2. Always process the closest unvisited city next (this is why we
#      use a Min-Heap - it gives us the smallest distance city fast).
#   3. For each neighbor of that city, check if going through the
#      current city gives a SHORTER path than what we currently know.
#      If yes, update it ("relax" the edge).
#   4. Repeat until all cities are processed.
#
# Time complexity: O((V + E) log V) using a min-heap, where V = cities,
# E = roads. The log V factor comes from heap push/pop operations.
# Space complexity: O(V) for the distance table and heap.

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "task1_data_structures"))

from city import City
from min_heap import MinHeap
from graph import Graph


def dijkstra(graph, source):
    distances = {city_id: float("inf") for city_id in graph.get_all_cities()}
    distances[source] = 0

    previous = {city_id: None for city_id in graph.get_all_cities()}  # to rebuild the path later

    heap = MinHeap()
    for city_id in graph.get_all_cities():
        dist = 0 if city_id == source else float("inf")
        heap.push(City(city_id, str(city_id), 0, 0, 0, distance=dist))

    visited = set()

    while not heap.is_empty():
        current = heap.pop()
        current_id = current.city_id

        if current_id in visited:
            continue  # already found the shortest path to this one, skip
        visited.add(current_id)

        for neighbor_id, weight in graph.get_neighbors(current_id):
            if neighbor_id in visited:
                continue

            new_distance = distances[current_id] + weight
            if new_distance < distances[neighbor_id]:
                distances[neighbor_id] = new_distance
                previous[neighbor_id] = current_id
                heap.decrease_key(neighbor_id, new_distance)

    return distances, previous


def get_path(previous, target):
    # walks backward from target to source using the "previous" map
    path = []
    current = target
    while current is not None:
        path.append(current)
        current = previous[current]
    path.reverse()
    return path


# Runs only when you execute this file directly:
# python task2_graph_algorithms\dijkstra.py
if __name__ == "__main__":
    g = Graph(directed=True)

    # 1=Kathmandu, 2=Pokhara, 3=Butwal, 4=Biratnagar, 5=Dharan
    g.add_road(1, 2, 200)
    g.add_road(1, 4, 400)
    g.add_road(2, 3, 80)
    g.add_road(4, 5, 40)
    g.add_road(3, 4, 350)

    distances, previous = dijkstra(g, source=1)

    print("Shortest distances from city 1 (Kathmandu):")
    for city_id in sorted(distances.keys()):
        print(f"  City {city_id}: distance = {distances[city_id]}")

    print("\nShortest path from 1 to 5 (Dharan):")
    path = get_path(previous, 5)
    print("  ", " -> ".join(str(c) for c in path))