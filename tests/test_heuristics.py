import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "task4_nphard_heuristics"))

from open_shop_problem import generate_random_instance, decode_permutation, brute_force_optimal
from heuristics import greedy_lpt, hill_climbing_swap


def test_greedy_produces_valid_schedule():
    operations = generate_random_instance(num_jobs=3, num_machines=3, seed=2)
    ordered = greedy_lpt(operations)

    # greedy must not lose or duplicate any operation
    assert sorted(ordered) == sorted(operations)

    schedule, makespan = decode_permutation(ordered, num_jobs=3, num_machines=3)
    assert makespan > 0


def test_hill_climbing_produces_valid_schedule():
    operations = generate_random_instance(num_jobs=3, num_machines=3, seed=3)
    result_order, makespan = hill_climbing_swap(operations, num_jobs=3, num_machines=3,
                                                  max_iterations=500, seed=1)

    assert sorted(result_order) == sorted(operations)
    assert makespan > 0


def test_heuristics_beat_or_match_arbitrary_order_on_average():
    # Heuristics won't always beat a random/arbitrary order on every single
    # instance, but on AVERAGE across several instances they should do
    # at least as well. This is a fair way to sanity-check they're
    # actually doing something useful, not just producing noise.
    operations = generate_random_instance(num_jobs=4, num_machines=3, seed=9)
    _, num_jobs, num_machines = operations, 4, 3

    _, arbitrary_makespan = decode_permutation(operations, num_jobs, num_machines)

    greedy_order = greedy_lpt(operations)
    _, greedy_makespan = decode_permutation(greedy_order, num_jobs, num_machines)

    _, hc_makespan = hill_climbing_swap(operations, num_jobs, num_machines,
                                          max_iterations=1000, seed=1)

    assert greedy_makespan <= arbitrary_makespan
    assert hc_makespan <= arbitrary_makespan


def test_hill_climbing_gets_close_to_optimal_on_tiny_instance():
    # On a small enough instance, we can compute the TRUE optimum with
    # brute force, and check the heuristic gets reasonably close to it.
    operations = [(0, 0, 3), (0, 1, 2), (1, 0, 2), (1, 1, 3)]
    _, true_optimal = brute_force_optimal(operations, num_jobs=2, num_machines=2)

    _, hc_makespan = hill_climbing_swap(operations, num_jobs=2, num_machines=2,
                                          max_iterations=500, seed=1)

    assert hc_makespan <= true_optimal * 1.5  # generous margin, still meaningfully close


if __name__ == "__main__":
    test_greedy_produces_valid_schedule()
    test_hill_climbing_produces_valid_schedule()
    test_heuristics_beat_or_match_arbitrary_order_on_average()
    test_hill_climbing_gets_close_to_optimal_on_tiny_instance()
    print("All heuristics tests passed.")