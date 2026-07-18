# Benchmark script - measures how long BST, AVL, Hash Table, and Min-Heap
# actually take at different sizes (n = 100, 1000, 10000), and saves the
# results as a CSV file and some graphs. This is the empirical evidence
# for the "theory vs actual performance" part of the report.

import os
import time
import random
import csv

from city import City
from bst import BST
from avl_tree import AVLTree
from hash_table import HashTable
from min_heap import MinHeap

RESULTS_DIR = os.path.join(os.path.dirname(__file__), "results")
SIZES = [100, 1000, 10000]
SAMPLE_SIZE = 200  # how many search/delete/peek operations we time, per test


def make_cities(n, sorted_order=False):
    ids = list(range(n))
    if not sorted_order:
        random.shuffle(ids)

    cities = []
    for i in ids:
        c = City(i, f"City{i}", random.uniform(-90, 90), random.uniform(-180, 180),
                  random.randint(1000, 1000000))
        cities.append(c)
    return cities


def time_tree(tree_class, cities, ids_to_test):
    tree = tree_class()

    start = time.perf_counter()
    for c in cities:
        tree.insert(c)
    insert_time = time.perf_counter() - start

    height = tree.height()

    start = time.perf_counter()
    for city_id in ids_to_test:
        tree.search(city_id)
    search_time = time.perf_counter() - start

    start = time.perf_counter()
    for city_id in ids_to_test:
        tree.delete(city_id)
    delete_time = time.perf_counter() - start

    return insert_time, search_time, delete_time, height


def time_hash_table(cities, ids_to_test):
    table = HashTable()

    start = time.perf_counter()
    for c in cities:
        table.insert(c)
    insert_time = time.perf_counter() - start

    start = time.perf_counter()
    for city_id in ids_to_test:
        table.search(city_id)
    search_time = time.perf_counter() - start

    start = time.perf_counter()
    for city_id in ids_to_test:
        table.delete(city_id)
    delete_time = time.perf_counter() - start

    return insert_time, search_time, delete_time


def time_heap(cities, num_peeks=200):
    heap = MinHeap()

    start = time.perf_counter()
    for c in cities:
        heap.push(c)
    insert_time = time.perf_counter() - start

    # peek is the fair comparison to tree/hash "search" - O(1), doesn't
    # remove anything, so we can call it repeatedly like the other tests do
    start = time.perf_counter()
    for _ in range(num_peeks):
        heap.peek()
    peek_time = time.perf_counter() - start

    return insert_time, peek_time


def run_all_benchmarks():
    os.makedirs(RESULTS_DIR, exist_ok=True)
    rows = []

    for n in SIZES:
        random.seed(42)  # same random cities each time we run this, for fair comparison
        cities = make_cities(n)
        sample_ids = random.sample(range(n), min(SAMPLE_SIZE, n))

        # BST
        ins, srch, dele, height = time_tree(BST, cities, sample_ids)
        rows.append(["BST", n, ins, srch, dele, height])
        print(f"BST        n={n:6d}  insert={ins:.4f}s  search={srch:.4f}s  height={height}")

        # AVL
        ins, srch, dele, height = time_tree(AVLTree, cities, sample_ids)
        rows.append(["AVL", n, ins, srch, dele, height])
        print(f"AVL        n={n:6d}  insert={ins:.4f}s  search={srch:.4f}s  height={height}")

        # Hash Table
        ins, srch, dele = time_hash_table(cities, sample_ids)
        rows.append(["HashTable", n, ins, srch, dele, None])
        print(f"HashTable  n={n:6d}  insert={ins:.4f}s  search={srch:.4f}s")

        # Min-Heap
        ins, peek = time_heap(cities)
        rows.append(["MinHeap", n, ins, peek, None, None])
        print(f"MinHeap    n={n:6d}  insert={ins:.4f}s  peek={peek:.4f}s")

    # save results to a CSV file
    csv_path = os.path.join(RESULTS_DIR, "benchmark_results.csv")
    with open(csv_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["structure", "n", "insert_time", "search_or_peek_time", "delete_time", "height"])
        writer.writerows(rows)
    print(f"\nSaved results to {csv_path}")

    return rows


def show_worst_case_heights():
    # Sorted insertion is the WORST case for a plain BST - it becomes a
    # straight line. AVL should stay short no matter what order we insert in.
    print("\nWorst case test: inserting cities in SORTED order")
    print(f"{'n':>8} {'BST height':>12} {'AVL height':>12}")

    for n in SIZES:
        cities = make_cities(n, sorted_order=True)
        bst = BST()
        avl = AVLTree()
        for c in cities:
            bst.insert(c)
            avl.insert(c)
        print(f"{n:>8} {bst.height():>12} {avl.height():>12}")


def make_graphs(rows):
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib not installed - skipping graphs. Run: pip install matplotlib")
        return

    structures = ["BST", "AVL", "HashTable", "MinHeap"]
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    for name in structures:
        xs = [r[1] for r in rows if r[0] == name]
        insert_times = [r[2] for r in rows if r[0] == name]
        search_times = [r[3] for r in rows if r[0] == name]
        axes[0].plot(xs, insert_times, marker="o", label=name)
        axes[1].plot(xs, search_times, marker="o", label=name)

    axes[0].set_title("Insert time vs n")
    axes[0].set_xlabel("n")
    axes[0].set_ylabel("time (seconds)")
    axes[0].set_xscale("log")
    axes[0].legend()

    axes[1].set_title("Search time vs n (MinHeap: peek time)")
    axes[1].set_xlabel("n")
    axes[1].set_ylabel("time (seconds)")
    axes[1].set_xscale("log")
    axes[1].legend()

    plt.tight_layout()
    out_path = os.path.join(RESULTS_DIR, "task1_benchmark_plots.png")
    plt.savefig(out_path, dpi=150)
    print(f"Saved graphs to {out_path}")


if __name__ == "__main__":
    results = run_all_benchmarks()
    make_graphs(results)
    show_worst_case_heights()