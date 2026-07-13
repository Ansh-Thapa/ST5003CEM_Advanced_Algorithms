# Benchmark script for Task 2 - times Dijkstra, Prim, and Bellman-Ford at
# different graph sizes, and compares sparse vs dense graphs. Also draws
# a small example graph showing what each algorithm picks, side by side.

import os
import time
import random
import csv
import math

from graph import Graph
from dijkstra import dijkstra
from prim import prim_mst
from bellman_ford import bellman_ford

RESULTS_DIR = os.path.join(os.path.dirname(__file__), "results")
SIZES = [50, 100, 200]


def make_random_graph(num_cities, edges_per_city, directed=True):
    # edges_per_city controls how sparse/dense the graph is:
    #   small number (e.g. 2) -> sparse graph (like a real road network)
    #   large number (close to num_cities) -> dense graph
    g = Graph(directed=directed)
    for i in range(num_cities):
        g.add_city(i)

    for i in range(num_cities):
        possible_targets = [j for j in range(num_cities) if j != i]
        num_edges = min(edges_per_city, len(possible_targets))
        targets = random.sample(possible_targets, num_edges)
        for t in targets:
            weight = random.randint(1, 100)
            g.add_road(i, t, weight)

    return g


def time_dijkstra(graph):
    start = time.perf_counter()
    dijkstra(graph, source=0)
    return time.perf_counter() - start


def time_bellman_ford(graph):
    start = time.perf_counter()
    bellman_ford(graph, source=0)
    return time.perf_counter() - start


def time_prim(graph):
    start = time.perf_counter()
    prim_mst(graph, start=0)
    return time.perf_counter() - start


def run_benchmarks():
    os.makedirs(RESULTS_DIR, exist_ok=True)
    rows = []

    for n in SIZES:
        random.seed(42)

        # ---------- SPARSE ----------
        # directed version, for Dijkstra and Bellman-Ford
        sparse_directed = make_random_graph(n, edges_per_city=2, directed=True)
        dij_time = time_dijkstra(sparse_directed)
        bf_time = time_bellman_ford(sparse_directed)

        # undirected version (same density), for Prim
        sparse_undirected = make_random_graph(n, edges_per_city=2, directed=False)
        prim_time = time_prim(sparse_undirected)

        rows.append(["Dijkstra", "sparse", n, sparse_directed.num_roads(), dij_time])
        rows.append(["BellmanFord", "sparse", n, sparse_directed.num_roads(), bf_time])
        rows.append(["Prim", "sparse", n, sparse_undirected.num_roads(), prim_time])
        print(f"SPARSE  n={n:5d}  Dijkstra={dij_time:.6f}s  "
              f"BellmanFord={bf_time:.6f}s  Prim={prim_time:.6f}s")

        # ---------- DENSE ----------
        edges_per_city_dense = max(2, n // 3)

        dense_directed = make_random_graph(n, edges_per_city=edges_per_city_dense, directed=True)
        dij_time = time_dijkstra(dense_directed)
        bf_time = time_bellman_ford(dense_directed)

        dense_undirected = make_random_graph(n, edges_per_city=edges_per_city_dense, directed=False)
        prim_time = time_prim(dense_undirected)

        rows.append(["Dijkstra", "dense", n, dense_directed.num_roads(), dij_time])
        rows.append(["BellmanFord", "dense", n, dense_directed.num_roads(), bf_time])
        rows.append(["Prim", "dense", n, dense_undirected.num_roads(), prim_time])
        print(f"DENSE   n={n:5d}  Dijkstra={dij_time:.6f}s  "
              f"BellmanFord={bf_time:.6f}s  Prim={prim_time:.6f}s")

    csv_path = os.path.join(RESULTS_DIR, "benchmark_results.csv")
    with open(csv_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["algorithm", "density", "num_cities", "num_edges", "time_seconds"])
        writer.writerows(rows)
    print(f"\nSaved results to {csv_path}")

    return rows


def make_graphs(rows):
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib not installed - skipping graphs. Run: pip install matplotlib")
        return

    algorithms = ["Dijkstra", "Prim", "BellmanFord"]
    display_names = {"Dijkstra": "Dijkstra", "Prim": "Prim", "BellmanFord": "Bellman-Ford"}

    # ---- Sparse graph plot ----
    fig1, ax1 = plt.subplots(figsize=(9, 6))
    for algo in algorithms:
        xs = [r[2] for r in rows if r[0] == algo and r[1] == "sparse"]
        ys = [r[4] for r in rows if r[0] == algo and r[1] == "sparse"]
        ax1.plot(xs, ys, marker="o", label=display_names[algo])
    ax1.set_title("Algorithm runtime vs n (sparse graph)")
    ax1.set_xlabel("Number of nodes (n)")
    ax1.set_ylabel("Time (seconds)")
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    plt.tight_layout()
    sparse_path = os.path.join(RESULTS_DIR, "task2_sparse_runtime.png")
    plt.savefig(sparse_path, dpi=150)
    plt.close(fig1)
    print(f"Saved sparse graph plot to {sparse_path}")

    # ---- Dense graph plot ----
    fig2, ax2 = plt.subplots(figsize=(9, 6))
    for algo in algorithms:
        xs = [r[2] for r in rows if r[0] == algo and r[1] == "dense"]
        ys = [r[4] for r in rows if r[0] == algo and r[1] == "dense"]
        ax2.plot(xs, ys, marker="o", label=display_names[algo])
    ax2.set_title("Algorithm runtime vs n (dense graph)")
    ax2.set_xlabel("Number of nodes (n)")
    ax2.set_ylabel("Time (seconds)")
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    plt.tight_layout()
    dense_path = os.path.join(RESULTS_DIR, "task2_dense_runtime.png")
    plt.savefig(dense_path, dpi=150)
    plt.close(fig2)
    print(f"Saved dense graph plot to {dense_path}")


def draw_one_graph(ax, roads, positions, highlighted_edges, title):
    for a, b, w in roads:
        x1, y1 = positions[a]
        x2, y2 = positions[b]
        is_highlighted = (a, b) in highlighted_edges or (b, a) in highlighted_edges
        color = "red" if is_highlighted else "lightgray"
        linewidth = 3 if is_highlighted else 1
        ax.plot([x1, x2], [y1, y2], color=color, linewidth=linewidth, zorder=1)
        ax.text((x1 + x2) / 2, (y1 + y2) / 2, str(w), fontsize=9, color="blue")

    for node_id, (x, y) in positions.items():
        ax.scatter([x], [y], s=500, color="lightblue", zorder=2)
        ax.text(x, y, str(node_id), ha="center", va="center", fontweight="bold", zorder=3)

    ax.set_title(title)
    ax.axis("off")


def visualize_small_example():
    # Draws ONE small example graph three times side by side, highlighting
    # in red what Dijkstra, Prim, and Bellman-Ford each pick, so you can
    # SEE the difference between the three algorithms' outputs.
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib not installed - skipping visualization.")
        return

    g_directed = Graph(directed=True)
    g_undirected = Graph(directed=False)
    roads = [(0, 1, 4), (0, 2, 1), (2, 1, 2), (1, 3, 1), (2, 3, 5)]
    for a, b, w in roads:
        g_directed.add_road(a, b, w)
        g_undirected.add_road(a, b, w)

    # ---- Dijkstra: shortest path tree from city 0 ----
    _, dijkstra_previous = dijkstra(g_directed, source=0)
    dijkstra_edges = set()
    for city_id, came_from in dijkstra_previous.items():
        if came_from is not None:
            dijkstra_edges.add((came_from, city_id))

    # ---- Prim: minimum spanning tree from city 0 ----
    mst_edges, _ = prim_mst(g_undirected, start=0)
    prim_edges = set()
    for a, b, w in mst_edges:
        prim_edges.add((a, b))
        prim_edges.add((b, a))

    # ---- Bellman-Ford: shortest path tree from city 0 (same graph, no negative weights here) ----
    _, bf_previous, _ = bellman_ford(g_directed, source=0)
    bf_edges = set()
    for city_id, came_from in bf_previous.items():
        if came_from is not None:
            bf_edges.add((came_from, city_id))

    # place the 4 cities in a circle so we can draw them
    node_ids = [0, 1, 2, 3]
    positions = {}
    for i, node_id in enumerate(node_ids):
        angle = 2 * math.pi * i / len(node_ids)
        positions[node_id] = (math.cos(angle), math.sin(angle))

    fig, axes = plt.subplots(1, 3, figsize=(16, 5))

    draw_one_graph(axes[0], roads, positions, dijkstra_edges, "Dijkstra shortest-path tree (from city 0)")
    draw_one_graph(axes[1], roads, positions, prim_edges, "Prim MST (from city 0)")
    draw_one_graph(axes[2], roads, positions, bf_edges, "Bellman-Ford shortest-path tree (from city 0)")

    plt.tight_layout()
    out_path = os.path.join(RESULTS_DIR, "task2_algorithm_visualization.png")
    plt.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"Saved visualization to {out_path}")


if __name__ == "__main__":
    results = run_benchmarks()
    make_graphs(results)
    visualize_small_example()