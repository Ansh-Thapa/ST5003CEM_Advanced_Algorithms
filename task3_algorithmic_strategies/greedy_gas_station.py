# Gas Station Circuit (Greedy)
#
# Problem: n gas stations arranged in a circle. At station i, you gain
# gas[i] fuel, then it costs cost[i] fuel to drive to station i+1.
# Find a starting station where you can complete the full circle without
# your tank ever going negative. If no such station exists, return -1.
#
# Greedy choice: walk through the stations once, keeping a running total
# tank = (gas so far) - (cost so far). Whenever tank drops below 0 at some
# station i, it means NONE of the stations from the current start up to i
# could have been a valid starting point either - because if you'd started
# from any of them, you'd have even less fuel by the time you reached i
# (you'd be missing whatever surplus you built up before them). So we can
# safely jump the candidate start straight to i+1 and reset the tank to 0.
#
# Proof sketch of why the greedy choice is safe:
#   Suppose start=s runs out of fuel at station i (tank goes negative).
#   For any station k where s <= k < i, the cumulative fuel from s to k
#   was >= 0 (otherwise we'd have failed earlier, at k, not at i).
#   Starting from k instead of s means we LOSE that non-negative surplus
#   from s to k, so we hit at least as much trouble by station i, if not
#   more. So no station between s and i (inclusive) can be a valid start.
#   This justifies skipping all of them at once.
#
# Overall feasibility check: a solution exists if and only if
# total(gas) >= total(cost). If a solution exists, it is UNIQUE.
#
# Time complexity: O(n) - a single pass through the stations.
# Space complexity: O(1) - just a few running totals.

def find_starting_station_greedy(gas, cost):
    total_surplus = 0   # gas - cost over the WHOLE circuit, decides if any answer exists
    tank = 0             # gas - cost since the current candidate start
    start = 0

    for i in range(len(gas)):
        diff = gas[i] - cost[i]
        total_surplus += diff
        tank += diff

        if tank < 0:
            # can't reach here from 'start' - try starting fresh from i+1
            start = i + 1
            tank = 0

    if total_surplus < 0:
        return -1  # not enough total fuel in the whole circuit, no answer possible

    return start


def find_starting_station_brute_force(gas, cost):
    # Exact / brute-force approach: try every possible starting station,
    # and actually simulate the full circuit for each one.
    # Time complexity: O(n^2) - n possible starts, each simulated in O(n).
    # Used here only to check the greedy answer is correct, not as the
    # solution we'd actually ship (greedy is far more efficient at O(n)).
    n = len(gas)

    for start in range(n):
        tank = 0
        completed = True
        for step in range(n):
            i = (start + step) % n
            tank += gas[i] - cost[i]
            if tank < 0:
                completed = False
                break
        if completed:
            return start

    return -1


# Runs only when you execute this file directly:
# python task3_algorithmic_strategies\greedy_gas_station.py
if __name__ == "__main__":
    print("Example 1: a solution exists")
    gas = [1, 2, 3, 4, 5]
    cost = [3, 4, 5, 1, 2]
    print("gas: ", gas)
    print("cost:", cost)
    print("Greedy answer:     ", find_starting_station_greedy(gas, cost))
    print("Brute-force answer:", find_starting_station_brute_force(gas, cost))

    print("\nExample 2: no solution exists (not enough total fuel)")
    gas2 = [2, 3, 4]
    cost2 = [3, 4, 3]
    print("gas: ", gas2)
    print("cost:", cost2)
    print("Greedy answer:     ", find_starting_station_greedy(gas2, cost2))
    print("Brute-force answer:", find_starting_station_brute_force(gas2, cost2))