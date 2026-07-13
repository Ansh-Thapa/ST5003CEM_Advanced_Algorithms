import sys
import os
import random

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "task3_algorithmic_strategies"))

from greedy_gas_station import find_starting_station_greedy, find_starting_station_brute_force


def test_solution_exists():
    gas = [1, 2, 3, 4, 5]
    cost = [3, 4, 5, 1, 2]
    assert find_starting_station_greedy(gas, cost) == 3
    assert find_starting_station_brute_force(gas, cost) == 3


def test_no_solution():
    gas = [2, 3, 4]
    cost = [3, 4, 3]
    assert find_starting_station_greedy(gas, cost) == -1
    assert find_starting_station_brute_force(gas, cost) == -1


def test_single_station():
    assert find_starting_station_greedy([5], [3]) == 0
    assert find_starting_station_greedy([2], [5]) == -1


def test_greedy_matches_brute_force_on_random_cases():
    # Since brute-force always finds the truly correct answer (just
    # slowly), comparing greedy vs brute-force on many random cases is
    # strong evidence the greedy algorithm is correct.
    random.seed(1)
    for _ in range(200):
        n = random.randint(1, 10)
        gas = [random.randint(0, 10) for _ in range(n)]
        cost = [random.randint(0, 10) for _ in range(n)]

        greedy_answer = find_starting_station_greedy(gas, cost)
        brute_answer = find_starting_station_brute_force(gas, cost)

        # both should agree on whether a solution exists
        assert (greedy_answer == -1) == (brute_answer == -1)

        # if a solution exists, greedy's answer must ALSO actually work
        if greedy_answer != -1:
            tank = 0
            for step in range(n):
                i = (greedy_answer + step) % n
                tank += gas[i] - cost[i]
                assert tank >= 0


if __name__ == "__main__":
    test_solution_exists()
    test_no_solution()
    test_single_station()
    test_greedy_matches_brute_force_on_random_cases()
    print("All Gas Station Circuit tests passed.")