# Weighted Job Scheduling (Dynamic Programming)
#
# Problem: We have a list of jobs, each with a start time, end time, and
# profit. We can only do jobs that DON'T overlap. Maximise total profit.
#
# Approach:
#   1. Sort jobs by end time.
#   2. For each job i, find the last job that finishes before job i starts
#      (call it p(i)) - so we can safely do both without overlap.
#   3. Define dp[i] = the best profit using only jobs 0...i.
#      Recurrence:
#        dp[i] = max( dp[i-1],                      <- skip job i
#                     job[i].profit + dp[p(i)] )     <- take job i
#      (dp[i-1] means "don't take job i", the other option means "take it,
#       plus whatever was the best profit before job i's conflicting jobs")
#   4. dp[n-1] (the last entry) is the answer.
#
# We use BOTTOM-UP (build a table from small subproblems to the full
# answer) rather than top-down recursion, since it's simpler to reason
# about and avoids recursion depth issues for large job lists.
#
# Time complexity: O(n log n) - sorting is O(n log n), finding p(i) for
# every job with binary search is O(log n) each, so O(n log n) total.
# Space complexity: O(n) for the dp table.

def find_last_non_conflicting(jobs, i):
    # binary search: find the largest index j < i where jobs[j].end <= jobs[i].start
    low, high = 0, i - 1
    result = -1
    while low <= high:
        mid = (low + high) // 2
        if jobs[mid][1] <= jobs[i][0]:  # jobs[mid] ends before jobs[i] starts
            result = mid
            low = mid + 1
        else:
            high = mid - 1
    return result


def weighted_job_scheduling(jobs):
    # jobs is a list of tuples: (start_time, end_time, profit)
    if not jobs:
        return 0, []

    jobs = sorted(jobs, key=lambda job: job[1])  # sort by end time
    n = len(jobs)

    dp = [0] * n
    dp[0] = jobs[0][2]  # only one job, take its profit

    # choice[i] tracks whether we included job i, so we can rebuild which jobs were picked
    choice = [False] * n
    choice[0] = True

    for i in range(1, n):
        profit_if_taken = jobs[i][2]
        p = find_last_non_conflicting(jobs, i)
        if p != -1:
            profit_if_taken += dp[p]

        profit_if_skipped = dp[i - 1]

        if profit_if_taken > profit_if_skipped:
            dp[i] = profit_if_taken
            choice[i] = True
        else:
            dp[i] = profit_if_skipped
            choice[i] = False

    # rebuild which jobs were picked by walking backward through the choice table
    selected_jobs = []
    i = n - 1
    while i >= 0:
        if choice[i]:
            selected_jobs.append(jobs[i])
            p = find_last_non_conflicting(jobs, i)
            i = p
        else:
            i -= 1

    selected_jobs.reverse()
    return dp[n - 1], selected_jobs


# Runs only when you execute this file directly:
# python task3_algorithmic_strategies\dp_job_scheduling.py
if __name__ == "__main__":
    # (start, end, profit)
    jobs = [
        (1, 3, 50),
        (2, 5, 20),
        (4, 6, 70),
        (6, 7, 60),
        (5, 8, 30),
        (7, 9, 100),
    ]

    print("All jobs (start, end, profit):")
    for j in jobs:
        print(" ", j)

    max_profit, selected = weighted_job_scheduling(jobs)

    print("\nMaximum profit:", max_profit)
    print("Jobs selected:")
    for j in selected:
        print(" ", j)