import os
import time
import random
import csv
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "task2_graph_algorithms"))

from graph import Graph
from sequential_bfs import sequential_bfs
from parallel_bfs import parallel_bfs

RESULTS_DIR = os.path.join(os.path.dirname(__file__), "results")
THREAD_COUNTS = [1, 2, 4, 8]
GRAPH_SIZES = [500, 2000]


def make_large_graph(num_cities, edges_per_city=5, seed=42):
    random.seed(seed)
    g = Graph(directed=True)
    for i in range(num_cities):
        g.add_city(i)
    for i in range(num_cities):
        for _ in range(edges_per_city):
            target = random.randint(0, num_cities - 1)
            if target != i:
                g.add_road(i, target, 1)
    return g


def time_sequential(graph, source):
    start = time.perf_counter()
    sequential_bfs(graph, source)
    return time.perf_counter() - start


def time_parallel(graph, source, num_threads):
    start = time.perf_counter()
    parallel_bfs(graph, source, num_threads=num_threads)
    return time.perf_counter() - start


def run_benchmarks():
    os.makedirs(RESULTS_DIR, exist_ok=True)
    rows = []

    for n in GRAPH_SIZES:
        graph = make_large_graph(n)

        seq_time = time_sequential(graph, source=0)
        rows.append(["Sequential", n, 1, seq_time, 1.0])
        print(f"n={n:5d}  Sequential:  time={seq_time:.5f}s")

        for threads in THREAD_COUNTS:
            par_time = time_parallel(graph, source=0, num_threads=threads)
            speedup = seq_time / par_time if par_time > 0 else 0
            rows.append(["Parallel", n, threads, par_time, speedup])
            print(f"n={n:5d}  Parallel({threads} threads): time={par_time:.5f}s  speedup={speedup:.2f}x")
        print()

    csv_path = os.path.join(RESULTS_DIR, "benchmark_results.csv")
    with open(csv_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["method", "num_cities", "num_threads", "time_seconds", "speedup"])
        writer.writerows(rows)
    print(f"Saved results to {csv_path}")

    return rows


def make_graphs(rows):
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib not installed - skipping graphs.")
        return

    fig, ax = plt.subplots(figsize=(8, 6))

    for n in GRAPH_SIZES:
        xs = [r[2] for r in rows if r[0] == "Parallel" and r[1] == n]
        ys = [r[4] for r in rows if r[0] == "Parallel" and r[1] == n]
        ax.plot(xs, ys, marker="o", label=f"n={n} cities")

    ax.axhline(y=1.0, color="gray", linestyle="--", label="No speedup (baseline)")
    ax.set_title("Speedup vs number of threads")
    ax.set_xlabel("number of threads")
    ax.set_ylabel("speedup (sequential time / parallel time)")
    ax.legend()
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    out_path = os.path.join(RESULTS_DIR, "task5_speedup_plot.png")
    plt.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"Saved plot to {out_path}")


if __name__ == "__main__":
    results = run_benchmarks()
    make_graphs(results)