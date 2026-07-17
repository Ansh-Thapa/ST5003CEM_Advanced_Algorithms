# Parallel BFS - splits each frontier level across multiple threads.

import sys
import os
import threading

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "task2_graph_algorithms"))

from graph import Graph


def parallel_bfs(graph, source, num_threads=4):
    distances = {source: 0}
    lock = threading.Lock()
    frontier = [source]

    def explore_chunk(chunk, current_level, next_frontier_shared, next_frontier_lock):
        local_found = []
        for city_id in chunk:
            for neighbor_id, weight in graph.get_neighbors(city_id):
                with lock:  # critical section: check-and-set must be atomic
                    if neighbor_id not in distances:
                        distances[neighbor_id] = current_level + 1
                        local_found.append(neighbor_id)
        with next_frontier_lock:
            next_frontier_shared.extend(local_found)

    while frontier:
        current_level = distances[frontier[0]]
        next_frontier = []
        next_frontier_lock = threading.Lock()

        # split the frontier into roughly equal chunks, one per thread
        chunk_size = max(1, len(frontier) // num_threads)
        chunks = [frontier[i:i + chunk_size] for i in range(0, len(frontier), chunk_size)]

        threads = []
        for chunk in chunks:
            t = threading.Thread(target=explore_chunk, args=(chunk, current_level, next_frontier, next_frontier_lock))
            threads.append(t)
            t.start()

        for t in threads:
            t.join()

        frontier = next_frontier

    return distances


if __name__ == "__main__":
    g = Graph(directed=True)
    g.add_road(1, 2, 1)
    g.add_road(1, 3, 1)
    g.add_road(2, 4, 1)
    g.add_road(3, 4, 1)
    g.add_road(4, 5, 1)

    distances = parallel_bfs(g, source=1, num_threads=4)
    print("Hop distances from city 1 (parallel BFS):")
    for city_id in sorted(distances):
        print(f"  City {city_id}: {distances[city_id]} hops")