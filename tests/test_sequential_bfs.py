import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "task2_graph_algorithms"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "task5_concurrent"))

from graph import Graph
from sequential_bfs import sequential_bfs


def test_simple_chain():
    g = Graph(directed=True)
    g.add_road(1, 2, 1)
    g.add_road(2, 3, 1)
    g.add_road(3, 4, 1)

    distances = sequential_bfs(g, source=1)
    assert distances == {1: 0, 2: 1, 3: 2, 4: 3}


def test_unreachable_city_not_included():
    g = Graph(directed=True)
    g.add_road(1, 2, 1)
    g.add_city(3)  # no road reaches city 3

    distances = sequential_bfs(g, source=1)
    assert 3 not in distances


def test_shortest_hop_path_picked_over_longer_one():
    g = Graph(directed=True)
    g.add_road(1, 2, 1)
    g.add_road(1, 3, 1)
    g.add_road(2, 4, 1)
    g.add_road(3, 4, 1)
    g.add_road(4, 5, 1)

    distances = sequential_bfs(g, source=1)
    assert distances[4] == 2  # via either 2 or 3, both length 2
    assert distances[5] == 3


if __name__ == "__main__":
    test_simple_chain()
    test_unreachable_city_not_included()
    test_shortest_hop_path_picked_over_longer_one()
    print("All sequential BFS tests passed.")