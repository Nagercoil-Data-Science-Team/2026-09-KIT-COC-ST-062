def calculate_ipc(instructions, cycles):
    if cycles == 0:
        return 0
    return instructions / cycles


def performance_overhead(baseline_time, defence_time):
    if baseline_time == 0:
        return 0
    return ((defence_time - baseline_time) / baseline_time) * 100


def cache_miss_rate(cache_hits, cache_misses):
    total = cache_hits + cache_misses
    if total == 0:
        return 0
    return (cache_misses / total) * 100


def branch_misprediction_rate(correct, incorrect):
    total = correct + incorrect
    if total == 0:
        return 0
    return (incorrect / total) * 100


def average_memory_latency(total_latency, memory_accesses):
    if memory_accesses == 0:
        return 0
    return total_latency / memory_accesses