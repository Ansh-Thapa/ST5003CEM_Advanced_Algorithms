import random


def generate_random_instance(num_jobs, num_machines, min_time=1, max_time=20, seed=None):
    # Returns a list of operations: (job_id, machine_id, duration).
    # Every job must appear with every machine exactly once.
    if seed is not None:
        random.seed(seed)

    operations = []
    for job in range(num_jobs):
        for machine in range(num_machines):
            duration = random.randint(min_time, max_time)
            operations.append((job, machine, duration))

    return operations


def decode_permutation(permutation, num_jobs, num_machines):
    # Turns an ordering of operations into an actual schedule.
    # Returns (schedule, makespan) where schedule maps
    # (job, machine) -> (start_time, end_time).
    next_free_job = [0] * num_jobs
    next_free_machine = [0] * num_machines
    schedule = {}

    for job, machine, duration in permutation:
        start = max(next_free_job[job], next_free_machine[machine])
        end = start + duration
        schedule[(job, machine)] = (start, end)
        next_free_job[job] = end
        next_free_machine[machine] = end

    makespan = max(end for start, end in schedule.values())
    return schedule, makespan


def brute_force_optimal(operations, num_jobs, num_machines):
    # Tries EVERY possible ordering and keeps the best one.
    # Only usable for tiny instances - there are (n*m)! possible
    # permutations, so this is for VALIDATION purposes only (checking our
    # heuristics against the true optimum on small examples), not a
    # practical solution method.
    import itertools

    best_makespan = float("inf")
    best_permutation = None

    for perm in itertools.permutations(operations):
        _, makespan = decode_permutation(perm, num_jobs, num_machines)
        if makespan < best_makespan:
            best_makespan = makespan
            best_permutation = perm

    return best_permutation, best_makespan


def print_schedule(schedule, num_jobs, num_machines):
    print("Job/Machine start-end times:")
    for job in range(num_jobs):
        row = []
        for machine in range(num_machines):
            start, end = schedule[(job, machine)]
            row.append(f"M{machine}:[{start}-{end}]")
        print(f"  Job {job}: " + "  ".join(row))


# Runs only when you execute this file directly:
# python task4_nphard_heuristics\open_shop_problem.py
if __name__ == "__main__":
    print("Tiny example: 2 jobs, 2 machines (brute-force feasible here)")
    operations = generate_random_instance(num_jobs=2, num_machines=2, seed=1)
    print("Operations (job, machine, duration):", operations)

    best_perm, best_makespan = brute_force_optimal(operations, num_jobs=2, num_machines=2)
    schedule, makespan = decode_permutation(best_perm, num_jobs=2, num_machines=2)
    print("\nOptimal makespan (brute force):", best_makespan)
    print_schedule(schedule, num_jobs=2, num_machines=2)

    print("\n" + "=" * 50)
    print("Larger example: 4 jobs, 3 machines (3+ machines = genuinely NP-Hard)")
    operations2 = generate_random_instance(num_jobs=4, num_machines=3, seed=2)
    print("Operations:", operations2)

    # just decode operations in the order they were generated (no strategy yet -
    # heuristics come in the next commits)
    schedule2, makespan2 = decode_permutation(operations2, num_jobs=4, num_machines=3)
    print("\nMakespan using arbitrary (unoptimised) order:", makespan2)
    print_schedule(schedule2, num_jobs=4, num_machines=3)