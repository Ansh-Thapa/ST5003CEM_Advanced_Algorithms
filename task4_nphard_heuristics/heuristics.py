# Heuristics for Open Shop Scheduling.
# 1. Greedy (LPT - Longest Processing Time first): schedule longest ops first.
# 2. Local search (hill climbing with swaps): randomly swap two operations,
#    keep the swap if it improves makespan, undo it otherwise.

import random
import time

from open_shop_problem import decode_permutation


def greedy_lpt(operations):
    # Sort operations longest-first. O(k log k).
    return sorted(operations, key=lambda op: op[2], reverse=True)


def hill_climbing_swap(operations, num_jobs, num_machines, max_iterations=1000, seed=None):
    # Start from a random order, repeatedly try swapping two operations,
    # keep the swap only if it lowers the makespan. Stop after
    # max_iterations, or early if stuck with no improvement for a while.
    if seed is not None:
        random.seed(seed)

    current = list(operations)
    random.shuffle(current)
    _, current_makespan = decode_permutation(current, num_jobs, num_machines)

    no_improve_streak = 0

    for _ in range(max_iterations):
        i, j = random.sample(range(len(current)), 2)
        current[i], current[j] = current[j], current[i]

        _, new_makespan = decode_permutation(current, num_jobs, num_machines)

        if new_makespan < current_makespan:
            current_makespan = new_makespan
            no_improve_streak = 0
        else:
            current[i], current[j] = current[j], current[i]  # undo
            no_improve_streak += 1

        if no_improve_streak > 200:
            break

    return current, current_makespan


def run_heuristic_with_timing(heuristic_fn, *args, **kwargs):
    start = time.perf_counter()
    result = heuristic_fn(*args, **kwargs)
    elapsed = time.perf_counter() - start
    return result, elapsed


if __name__ == "__main__":
    from open_shop_problem import generate_random_instance

    num_jobs, num_machines = 5, 4
    operations = generate_random_instance(num_jobs, num_machines, seed=10)
    print(f"Instance: {num_jobs} jobs, {num_machines} machines, {len(operations)} operations")

    print("\n--- Greedy (LPT) heuristic ---")
    (greedy_order, ), greedy_time = run_heuristic_with_timing(lambda ops: (greedy_lpt(ops),), operations)
    _, greedy_makespan = decode_permutation(greedy_order, num_jobs, num_machines)
    print(f"Makespan: {greedy_makespan}   Time: {greedy_time:.6f}s")

    print("\n--- Hill Climbing (swap-based local search) ---")
    (hc_order, hc_makespan), hc_time = run_heuristic_with_timing(
        hill_climbing_swap, operations, num_jobs, num_machines, max_iterations=2000, seed=1
    )
    print(f"Makespan: {hc_makespan}   Time: {hc_time:.6f}s")

    print("\n--- Arbitrary (unoptimised) order, for comparison ---")
    _, arbitrary_makespan = decode_permutation(operations, num_jobs, num_machines)
    print(f"Makespan: {arbitrary_makespan}")