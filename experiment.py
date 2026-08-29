import random

from security_metrics import attack_success_rate
from performance_metrics import calculate_ipc
from performance_metrics import cache_miss_rate
from performance_metrics import branch_misprediction_rate
from performance_metrics import average_memory_latency


ATTACKS = [
    "Spectre-V1",
    "Spectre-V2",
    "Prime+Probe",
    "Flush+Reload"
]


MODES = [
    "baseline",
    "existing",
    "saldm"
]


def run_experiment(
    architecture,
    mode,
    iterations=100
):

    results = []

    if architecture == "RISCV":

        memory_latency = 100

        l1_latency = 2

        pipeline_depth = 5

    else:

        memory_latency = 80

        l1_latency = 1

        pipeline_depth = 14

    for attack in ATTACKS:

        for iteration in range(iterations):

            instructions = 1000 + random.randint(-50, 50)

            base_cycles = (
                instructions
                * pipeline_depth
                / 5
            )

            cache_hits = random.randint(40, 70)

            cache_misses = random.randint(10, 30)

            branch_correct = random.randint(70, 90)

            branch_incorrect = random.randint(10, 30)

            memory_accesses = random.randint(
                40,
                80
            )

            total_memory_latency = (
                cache_hits * l1_latency
                +
                cache_misses * memory_latency
            )

            leakage = random.uniform(
                0.60,
                0.95
            )

            attack_success = True

            detection = False

            mitigation = False

            if mode == "baseline":

                detection = False

                mitigation = False

            elif mode == "existing":

                detection = True

                mitigation = True

                leakage *= 0.45

                attack_success = (
                    random.random() < 0.25
                )

                base_cycles *= 1.12

            elif mode == "saldm":

                risk = random.uniform(
                    0.0,
                    1.0
                )

                detection = risk >= 0.70

                mitigation = detection

                if mitigation:

                    leakage *= 0.25

                    attack_success = (
                        random.random() < 0.10
                    )

                    base_cycles *= 1.06

                else:

                    attack_success = (
                        random.random() < 0.40
                    )

            if mitigation:

                cache_misses = int(
                    cache_misses * 0.90
                )

            cycles = int(
                base_cycles
                +
                cache_misses * memory_latency
            )

            ipc_value = calculate_ipc(
                instructions,
                cycles
            )

            miss_rate = cache_miss_rate(
                cache_hits,
                cache_misses
            )

            misprediction_rate = (
                branch_misprediction_rate(
                    branch_correct,
                    branch_incorrect
                )
            )

            memory_latency_value = (
                average_memory_latency(
                    total_memory_latency,
                    memory_accesses
                )
            )

            results.append(
                {
                    "architecture": architecture,
                    "mode": mode,
                    "attack": attack,
                    "iteration": iteration + 1,
                    "instructions": instructions,
                    "cycles": cycles,
                    "ipc": ipc_value,
                    "cache_hits": cache_hits,
                    "cache_misses": cache_misses,
                    "cache_miss_rate": miss_rate,
                    "branch_correct": branch_correct,
                    "branch_incorrect": branch_incorrect,
                    "branch_misprediction_rate":
                        misprediction_rate,
                    "memory_accesses":
                        memory_accesses,
                    "memory_latency":
                        memory_latency_value,
                    "leakage": leakage,
                    "attack_success":
                        int(attack_success),
                    "detected":
                        int(detection),
                    "mitigation":
                        int(mitigation)
                }
            )

    return results