# Prim's Algorithm - finds the Minimum Spanning Tree (MST).
#
# MST = the smallest total set of roads that connects every city,
# with no cycles. Useful for things like "what's the cheapest way to
# lay cable/road connecting every city, using existing roads".
#
# NOTE: MST only makes sense on an UNDIRECTED graph (roads that work
# both ways), since "connecting" cities is a two-way idea.
#
# How it works:
#   1. Start from any city, mark it as "in the tree".
#   2. Look at all roads that connect a city already in the tree to a
#      city NOT in the tree. Pick the cheapest one.
#   3. Add that road and the new city to the tree.
#   4. Repeat until every city is in the tree.
#
# Time complexity: O((V + E) log V) using a min-heap (same idea as Dijkstra).
# Space complexity: O(V + E).

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "task1_data_structures"))

from city import City
from min_heap import MinHeap
from graph import Graph


def prim_mst(graph, start):
    in_tree = set([start])
    mst_edges = []  # list of (from_id, to_id, weight)
    total_weight = 0

    heap = MinHeap()
    # push all roads leaving the start city
    for neighbor_id, weight in graph.get_neighbors(start):
        # store the road info inside a City object's fields so the heap can sort by weight
        edge_city = City(neighbor_id, str(neighbor_id), 0, 0, 0, distance=weight)
        edge_city.came_from = start  # attach extra info: which city this road comes from
        heap.push(edge_city)

    while not heap.is_empty() and len(in_tree) < graph.num_cities():
        cheapest = heap.pop()

        if cheapest.city_id in in_tree:
            continue  # would create a cycle, skip it

        # accept this road
        in_tree.add(cheapest.city_id)
        mst_edges.append((cheapest.came_from, cheapest.city_id, cheapest.distance))
        total_weight += cheapest.distance

        # push all roads leaving the newly added city
        for neighbor_id, weight in graph.get_neighbors(cheapest.city_id):
            if neighbor_id not in in_tree:
                edge_city = City(neighbor_id, str(neighbor_id), 0, 0, 0, distance=weight)
                edge_city.came_from = cheapest.city_id
                heap.push(edge_city)

    return mst_edges, total_weight


# Runs only when you execute this file directly:
# python task2_graph_algorithms\prim.py
if __name__ == "__main__":
    g = Graph(directed=False)  # MST needs an undirected graph

    # 1=Kathmandu, 2=Pokhara, 3=Butwal, 4=Biratnagar, 5=Dharan
    g.add_road(1, 2, 200)
    g.add_road(1, 4, 400)
    g.add_road(2, 3, 80)
    g.add_road(4, 5, 40)
    g.add_road(3, 4, 350)

    mst_edges, total_weight = prim_mst(g, start=1)

    print("Minimum Spanning Tree roads:")
    for from_id, to_id, weight in mst_edges:
        print(f"  {from_id} - {to_id}  (weight={weight})")

    print("\nTotal MST weight:", total_weight)