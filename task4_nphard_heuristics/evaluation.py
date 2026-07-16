# Compares Greedy (LPT) vs Hill Climbing on several problem sizes.
# Measures both solution quality (makespan) and runtime, and saves
# results as a CSV + comparison graph.

import os
import csv

from open_shop_problem import generate_random_instance, decode_permutation
from heuristics import greedy_lpt, hill_climbing_swap, run_heuristic_with_timing

RESULTS_DIR = os.path.join(os.path.dirname(__file__), "results")
INSTANCE_SIZES = [(3, 3), (5, 4), (8, 5), (10, 6)]  # (num_jobs, num_machines)


def evaluate_all(seed=42):
    os.makedirs(RESULTS_DIR, exist_ok=True)
    rows = []

    for num_jobs, num_machines in INSTANCE_SIZES:
        operations = generate_random_instance(num_jobs, num_machines, seed=seed)
        num_ops = len(operations)

        _, arbitrary_makespan = decode_permutation(operations, num_jobs, num_machines)

        (greedy_order,), greedy_time = run_heuristic_with_timing(lambda ops: (greedy_lpt(ops),), operations)
        _, greedy_makespan = decode_permutation(greedy_order, num_jobs, num_machines)

        (hc_order, hc_makespan), hc_time = run_heuristic_with_timing(
            hill_climbing_swap, operations, num_jobs, num_machines, max_iterations=2000, seed=1
        )

        rows.append(["Arbitrary", num_jobs, num_machines, num_ops, arbitrary_makespan, 0.0])
        rows.append(["Greedy_LPT", num_jobs, num_machines, num_ops, greedy_makespan, greedy_time])
        rows.append(["HillClimbing", num_jobs, num_machines, num_ops, hc_makespan, hc_time])

        print(f"Jobs={num_jobs} Machines={num_machines} Ops={num_ops}")
        print(f"  Arbitrary:     makespan={arbitrary_makespan}")
        print(f"  Greedy LPT:    makespan={greedy_makespan}   time={greedy_time:.6f}s")
        print(f"  HillClimbing:  makespan={hc_makespan}   time={hc_time:.6f}s")
        print()

    csv_path = os.path.join(RESULTS_DIR, "evaluation_results.csv")
    with open(csv_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["method", "num_jobs", "num_machines", "num_ops", "makespan", "time_seconds"])
        writer.writerows(rows)
    print(f"Saved results to {csv_path}")

    return rows


def make_graphs(rows):
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib not installed - skipping graphs.")
        return

    methods = ["Arbitrary", "Greedy_LPT", "HillClimbing"]
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    for method in methods:
        xs = [r[3] for r in rows if r[0] == method]  # num_ops
        makespans = [r[4] for r in rows if r[0] == method]
        times = [r[5] for r in rows if r[0] == method]
        axes[0].plot(xs, makespans, marker="o", label=method)
        axes[1].plot(xs, times, marker="o", label=method)

    axes[0].set_title("Solution quality (makespan) vs problem size")
    axes[0].set_xlabel("number of operations")
    axes[0].set_ylabel("makespan (lower is better)")
    axes[0].legend()

    axes[1].set_title("Runtime vs problem size")
    axes[1].set_xlabel("number of operations")
    axes[1].set_ylabel("time (seconds)")
    axes[1].legend()

    plt.tight_layout()
    out_path = os.path.join(RESULTS_DIR, "task4_evaluation_plots.png")
    plt.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"Saved plots to {out_path}")


if __name__ == "__main__":
    results = evaluate_all()
    make_graphs(results)