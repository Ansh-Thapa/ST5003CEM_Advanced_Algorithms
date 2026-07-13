import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "task2_graph_algorithms"))

from graph import Graph
from prim import prim_mst
from bellman_ford import bellman_ford


def test_prim_simple_triangle():
    g = Graph(directed=False)
    g.add_road(1, 2, 10)
    g.add_road(2, 3, 5)
    g.add_road(1, 3, 20)  # most expensive - should NOT be picked for MST

    mst_edges, total_weight = prim_mst(g, start=1)

    assert total_weight == 15  # 10 + 5, cheaper than including the 20 road
    assert len(mst_edges) == 2  # connecting 3 cities needs exactly 2 roads


def test_bellman_ford_matches_expected_distances():
    g = Graph(directed=True)
    g.add_road(1, 2, 4)
    g.add_road(1, 3, 5)
    g.add_road(2, 3, -3)
    g.add_road(3, 4, 2)

    distances, previous, has_cycle = bellman_ford(g, source=1)

    assert has_cycle is False
    assert distances[1] == 0
    assert distances[2] == 4
    assert distances[3] == 1  # 4 + (-3), cheaper than the direct 5
    assert distances[4] == 3  # 1 + 2


def test_bellman_ford_detects_negative_cycle():
    g = Graph(directed=True)
    g.add_road(1, 2, 1)
    g.add_road(2, 3, -1)
    g.add_road(3, 1, -1)

    _, _, has_cycle = bellman_ford(g, source=1)
    assert has_cycle is True


if __name__ == "__main__":
    test_prim_simple_triangle()
    test_bellman_ford_matches_expected_distances()
    test_bellman_ford_detects_negative_cycle()
    print("All Prim/Bellman-Ford tests passed.")