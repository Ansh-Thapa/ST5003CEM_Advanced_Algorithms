import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "task2_graph_algorithms"))

from graph import Graph
from dijkstra import dijkstra, get_path


def test_simple_shortest_path():
    g = Graph(directed=True)
    g.add_road(1, 2, 10)
    g.add_road(2, 3, 5)
    g.add_road(1, 3, 20)  # direct route is longer than going via city 2

    distances, previous = dijkstra(g, source=1)

    assert distances[1] == 0
    assert distances[2] == 10
    assert distances[3] == 15  # 10 + 5, shorter than the direct 20

    path = get_path(previous, 3)
    assert path == [1, 2, 3]


def test_unreachable_city():
    g = Graph(directed=True)
    g.add_road(1, 2, 10)
    g.add_city(3)  # city 3 has no roads connecting to it

    distances, _ = dijkstra(g, source=1)

    assert distances[3] == float("inf")


def test_source_distance_is_zero():
    g = Graph(directed=True)
    g.add_road(1, 2, 5)

    distances, _ = dijkstra(g, source=1)
    assert distances[1] == 0


if __name__ == "__main__":
    test_simple_shortest_path()
    test_unreachable_city()
    test_source_distance_is_zero()
    print("All Dijkstra tests passed.")