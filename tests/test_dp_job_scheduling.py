import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "task3_algorithmic_strategies"))

from dp_job_scheduling import weighted_job_scheduling


def test_simple_no_overlap():
    jobs = [(1, 2, 10), (3, 4, 20), (5, 6, 30)]
    profit, selected = weighted_job_scheduling(jobs)
    assert profit == 60  # no overlaps, take everything
    assert len(selected) == 3


def test_choose_better_single_job_over_two_overlapping():
    # job (0,10,100) conflicts with both smaller jobs, but is worth more than both combined
    jobs = [(0, 10, 100), (0, 5, 40), (5, 10, 40)]
    profit, selected = weighted_job_scheduling(jobs)
    assert profit == 100
    assert selected == [(0, 10, 100)]


def test_classic_example():
    jobs = [(1, 3, 50), (2, 5, 20), (4, 6, 70), (6, 7, 60), (5, 8, 30), (7, 9, 100)]
    profit, selected = weighted_job_scheduling(jobs)
    assert profit == 280  # jobs (1,3,50) + (4,6,70) + (6,7,60) + (7,9,100) = 280


def test_empty_job_list():
    profit, selected = weighted_job_scheduling([])
    assert profit == 0
    assert selected == []


def test_single_job():
    profit, selected = weighted_job_scheduling([(1, 5, 99)])
    assert profit == 99
    assert selected == [(1, 5, 99)]


if __name__ == "__main__":
    test_simple_no_overlap()
    test_choose_better_single_job_over_two_overlapping()
    test_classic_example()
    test_empty_job_list()
    test_single_job()
    print("All Weighted Job Scheduling tests passed.")