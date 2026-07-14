import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "task4_nphard_heuristics"))

from open_shop_problem import generate_random_instance, decode_permutation, brute_force_optimal


def test_every_job_visits_every_machine():
    operations = generate_random_instance(num_jobs=3, num_machines=3, seed=5)
    assert len(operations) == 9  # 3 jobs x 3 machines

    for job in range(3):
        machines_for_job = [m for (j, m, d) in operations if j == job]
        assert sorted(machines_for_job) == [0, 1, 2]


def test_decode_gives_feasible_schedule():
    operations = generate_random_instance(num_jobs=3, num_machines=2, seed=7)
    schedule, makespan = decode_permutation(operations, num_jobs=3, num_machines=2)

    # no job should have two overlapping operations
    for job in range(3):
        job_times = sorted(schedule[(job, m)] for m in range(2))
        for i in range(len(job_times) - 1):
            assert job_times[i][1] <= job_times[i + 1][0]  # first ends before next starts

    # no machine should have two overlapping operations
    for machine in range(2):
        machine_times = sorted(schedule[(j, machine)] for j in range(3))
        for i in range(len(machine_times) - 1):
            assert machine_times[i][1] <= machine_times[i + 1][0]

    assert makespan == max(end for start, end in schedule.values())


def test_brute_force_matches_known_tiny_case():
    # 2 jobs, 2 machines, with easy-to-check-by-hand durations
    operations = [(0, 0, 3), (0, 1, 2), (1, 0, 2), (1, 1, 3)]
    best_perm, best_makespan = brute_force_optimal(operations, num_jobs=2, num_machines=2)
    # Best possible: run job0 on M0 (3) while job1 on M1 (3) at the same time,
    # then job0 on M1 (2) and job1 on M0 (2) - makespan = 5
    assert best_makespan == 5


if __name__ == "__main__":
    test_every_job_visits_every_machine()
    test_decode_gives_feasible_schedule()
    test_brute_force_matches_known_tiny_case()
    print("All Open Shop Problem tests passed.")