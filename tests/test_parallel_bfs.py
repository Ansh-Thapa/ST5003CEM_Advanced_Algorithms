import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "task2_graph_algorithms"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "task5_concurrent"))

from graph import Graph
from sequential_bfs import sequential_bfs
from parallel_bfs import parallel_bfs


def test_parallel_matches_sequential_simple_chain():
    g = Graph(directed=True)
    g.add_road(1, 2, 1)
    g.add_road(2, 3, 1)
    g.add_road(3, 4, 1)

    seq = sequential_bfs(g, source=1)
    par = parallel_bfs(g, source=1, num_threads=4)
    assert seq == par


def test_parallel_matches_sequential_diamond_shape():
    g = Graph(directed=True)
    g.add_road(1, 2, 1)
    g.add_road(1, 3, 1)
    g.add_road(2, 4, 1)
    g.add_road(3, 4, 1)
    g.add_road(4, 5, 1)

    seq = sequential_bfs(g, source=1)
    par = parallel_bfs(g, source=1, num_threads=4)
    assert seq == par


def test_parallel_matches_sequential_on_random_graph():
    # This is the important correctness check: running parallel BFS many
    # times on a graph with many shared neighbors (lots of race condition
    # opportunities) and confirming the result is IDENTICAL every time to
    # the trusted sequential version.
    import random
    random.seed(1)

    g = Graph(directed=True)
    for i in range(20):
        g.add_city(i)
    for i in range(20):
        for _ in range(3):
            target = random.randint(0, 19)
            if target != i:
                g.add_road(i, target, 1)

    seq = sequential_bfs(g, source=0)
    for _ in range(10):  # run several times - race conditions are timing-dependent
        par = parallel_bfs(g, source=0, num_threads=8)
        assert seq == par


if __name__ == "__main__":
    test_parallel_matches_sequential_simple_chain()
    test_parallel_matches_sequential_diamond_shape()
    test_parallel_matches_sequential_on_random_graph()
    print("All parallel BFS tests passed.")