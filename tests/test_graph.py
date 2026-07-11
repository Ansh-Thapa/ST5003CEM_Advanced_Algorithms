import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "task2_graph_algorithms"))

from graph import Graph


def test_add_road_directed():
    g = Graph(directed=True)
    g.add_road(1, 2, 10)

    assert g.get_neighbors(1) == [(2, 10)]
    assert g.get_neighbors(2) == []  # directed, so no road back


def test_add_road_undirected():
    g = Graph(directed=False)
    g.add_road(1, 2, 10)

    assert g.get_neighbors(1) == [(2, 10)]
    assert g.get_neighbors(2) == [(1, 10)]


def test_num_cities_and_roads():
    g = Graph(directed=True)
    g.add_road(1, 2, 5)
    g.add_road(2, 3, 5)
    g.add_road(1, 3, 8)

    assert g.num_cities() == 3
    assert g.num_roads() == 3


def test_city_with_no_roads():
    g = Graph(directed=True)
    g.add_city(1)

    assert g.get_neighbors(1) == []
    assert g.num_cities() == 1
    assert g.num_roads() == 0


if __name__ == "__main__":
    test_add_road_directed()
    test_add_road_undirected()
    test_num_cities_and_roads()
    test_city_with_no_roads()
    print("All Graph tests passed.")