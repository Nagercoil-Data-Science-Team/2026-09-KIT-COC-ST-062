from treat_model import Attacker
from treat_model import Victim
from treat_model import LeakageSource
from treat_model import ThreatModel

attacker = Attacker()

victim = Victim()

leakage_source = LeakageSource()

threat_model = ThreatModel(attacker, victim, leakage_source)

threat_model.display()

from cache import Cache

from branch_predictor import BranchPredictor

from speculation import SpeculationEngine


cache = Cache()

predictor = BranchPredictor()

speculation = SpeculationEngine()


print("CACHE SIMULATION")

result1 = cache.access(1000)

print("First Access:", result1)

result2 = cache.access(1000)

print("Second Access:", result2)

print("Cache Hit Rate:", cache.hit_rate())

print("Cache Miss Rate:", cache.miss_rate())


print("\nBRANCH PREDICTION")

prediction = predictor.update(1, True)

print("Prediction:", prediction)

prediction = predictor.update(1, True)

print("Prediction:", prediction)

prediction = predictor.update(1, False)

print("Prediction:", prediction)

print("Misprediction Rate:", predictor.misprediction_rate())


print("\nSPECULATIVE EXECUTION")

result = speculation.execute(True, False)

print("Prediction:", True)

print("Actual:", False)

print("Speculation Result:", result)

print("Speculative Instructions:", speculation.speculative_instructions)

print("Squashed Instructions:", speculation.squashed_instructions)

from cache import Cache

from branch_predictor import BranchPredictor

from speculation import SpeculationEngine

from spectre_v1 import SpectreV1Simulation

from spectre_v2 import SpectreV2Simulation


cache_v1 = Cache()

predictor_v1 = BranchPredictor()

speculation_v1 = SpeculationEngine()


spectre_v1 = SpectreV1Simulation(
    cache_v1,
    predictor_v1,
    speculation_v1
)


spectre_v1.train_branch()

v1_result = spectre_v1.attack()


print("====================================")

print("SPECTRE-V1 SIMULATION")

print("====================================")

print("Attack:", v1_result["attack"])

print("Prediction:", v1_result["prediction"])

print("Actual:", v1_result["actual"])

print("Misprediction:", v1_result["misprediction"])

print("Speculative Execution:", v1_result["speculative_execution"])

print("Cache Hit:", v1_result["cache_hit"])

print("Cache Latency:", v1_result["latency"])

print("Leakage:", v1_result["leakage"])


cache_v2 = Cache()

speculation_v2 = SpeculationEngine()


spectre_v2 = SpectreV2Simulation(
    cache_v2,
    speculation_v2
)


spectre_v2.train_target()

v2_result = spectre_v2.attack()


print("\n====================================")

print("SPECTRE-V2 SIMULATION")

print("====================================")

print("Attack:", v2_result["attack"])

print("Predicted Target:", v2_result["predicted_target"])

print("Actual Target:", v2_result["actual_target"])

print("Wrong Target:", v2_result["wrong_target"])

print("Speculative Execution:", v2_result["speculative_execution"])

print("Cache Hit:", v2_result["cache_hit"])

print("Cache Latency:", v2_result["latency"])

print("Leakage:", v2_result["leakage"])


print("\n====================================")

print("CACHE STATISTICS")

print("====================================")

print("V1 Cache Hits:", cache_v1.hits)

print("V1 Cache Misses:", cache_v1.misses)

print("V1 Cache Miss Rate:", cache_v1.miss_rate())

print("V2 Cache Hits:", cache_v2.hits)

print("V2 Cache Misses:", cache_v2.misses)

print("V2 Cache Miss Rate:", cache_v2.miss_rate())


print("\n====================================")

print("BRANCH STATISTICS")

print("====================================")

print("V1 Correct Predictions:", predictor_v1.correct)

print("V1 Incorrect Predictions:", predictor_v1.incorrect)

print("V1 Misprediction Rate:", predictor_v1.misprediction_rate())

from cache import Cache

from branch_predictor import BranchPredictor

from speculation import SpeculationEngine

from spectre_v1 import SpectreV1Simulation

from spectre_v2 import SpectreV2Simulation

from prime_probe import PrimeProbeSimulation

from flush_reload import FlushReloadSimulation


cache_v1 = Cache()

predictor_v1 = BranchPredictor()

speculation_v1 = SpeculationEngine()

spectre_v1 = SpectreV1Simulation(
    cache_v1,
    predictor_v1,
    speculation_v1
)

spectre_v1.train_branch()

v1_result = spectre_v1.attack()


print("====================================")

print("SPECTRE-V1 SIMULATION")

print("====================================")

print("Attack:", v1_result["attack"])

print("Prediction:", v1_result["prediction"])

print("Actual:", v1_result["actual"])

print("Misprediction:", v1_result["misprediction"])

print("Speculative Execution:", v1_result["speculative_execution"])

print("Cache Hit:", v1_result["cache_hit"])

print("Cache Latency:", v1_result["latency"])

print("Leakage:", v1_result["leakage"])


cache_v2 = Cache()

speculation_v2 = SpeculationEngine()

spectre_v2 = SpectreV2Simulation(
    cache_v2,
    speculation_v2
)

spectre_v2.train_target()

v2_result = spectre_v2.attack()


print("\n====================================")

print("SPECTRE-V2 SIMULATION")

print("====================================")

print("Attack:", v2_result["attack"])

print("Predicted Target:", v2_result["predicted_target"])

print("Actual Target:", v2_result["actual_target"])

print("Wrong Target:", v2_result["wrong_target"])

print("Speculative Execution:", v2_result["speculative_execution"])

print("Cache Hit:", v2_result["cache_hit"])

print("Cache Latency:", v2_result["latency"])

print("Leakage:", v2_result["leakage"])


cache_pp = Cache()

prime_probe = PrimeProbeSimulation(cache_pp)

prime_addresses = [
    1000,
    1064,
    1128,
    1192
]

victim_address = 1256

prime_probe.prime(prime_addresses)

prime_probe.victim_access(victim_address)

pp_result = prime_probe.probe(prime_addresses)


print("\n====================================")

print("PRIME+PROBE SIMULATION")

print("====================================")

print("Prime Latency:", pp_result["prime_latency"])

print("Probe Latency:", pp_result["probe_latency"])

print("Evicted Cache Lines:", pp_result["evicted_cache_lines"])

print("Leakage Score:", pp_result["leakage_score"])


cache_fr = Cache()

flush_reload = FlushReloadSimulation(
    cache_fr,
    threshold=10
)

shared_address = 2000

flush_reload.flush(shared_address)

flush_reload.victim_access(shared_address)

fr_result = flush_reload.reload(shared_address)


print("\n====================================")

print("FLUSH+RELOAD SIMULATION")

print("====================================")

print("Reload Latency:", fr_result["reload_latency"])

print("Cache Hit:", fr_result["cache_hit"])

print("Victim Accessed:", fr_result["victim_accessed"])

from config import ARCHITECTURES

from architecture_simulator import ArchitectureSimulator


def run_architecture(architecture_name):

    config = ARCHITECTURES[architecture_name]

    simulator = ArchitectureSimulator(
        architecture_name,
        config
    )

    configuration = simulator.get_configuration()

    print("\n====================================")

    print(architecture_name, "ARCHITECTURE")

    print("====================================")

    print("Pipeline Depth:", configuration["pipeline_depth"])

    print(
        "Branch Predictor Size:",
        configuration["branch_predictor_size"]
    )

    print(
        "L1 Cache Size:",
        configuration["l1_cache_size"]
    )

    print(
        "L1 Cache Latency:",
        configuration["l1_latency"]
    )

    print(
        "L2 Cache Size:",
        configuration["l2_cache_size"]
    )

    print(
        "Memory Latency:",
        configuration["memory_latency"]
    )

    execution_time = simulator.calculate_execution_time(
        1000
    )

    print(
        "Estimated Execution Time:",
        execution_time
    )

    return simulator


riscv = run_architecture("RISCV")

x86 = run_architecture("X86")

from saldm import SALDM


saldm = SALDM(threshold=0.7)


saldm.protection.register_sensitive_address(2688)


result = saldm.analyze(
    misprediction=True,
    speculative_access=True,
    cache_anomaly=0.9,
    branch_anomaly=0.8,
    timing_anomaly=0.9,
    repeated_training=True,
    sensitive_access=True,
    sensitive_address=2688
)


print("\n====================================")

print("SALDM SIMULATION")

print("====================================")

print("Speculation Score:", result["speculation_score"])

print("Risk Score:", result["risk_score"])

print("Leakage Detected:", result["leakage_detected"])

print("Mitigation:", result["mitigation"])

print("Sensitive State:", result["sensitive_state"])

from experiment import run_experiment

from ablation import run_ablation

from plots import plot_attack_success

from plots import plot_leakage

from plots import plot_ipc

from plots import plot_cache_miss_rate

from plots import plot_branch_misprediction

from plots import plot_memory_latency

from plots import plot_ablation


all_results = {}

all_ablation = {}


for architecture in [
    "RISCV",
    "X86"
]:

    architecture_results = []

    for mode in [
        "baseline",
        "existing",
        "saldm"
    ]:

        results = run_experiment(
            architecture,
            mode,
            iterations=100
        )

        architecture_results.extend(
            results
        )

    all_results[
        architecture
    ] = architecture_results


    ablation_results = run_ablation(
        architecture,
        iterations=100
    )

    all_ablation[
        architecture
    ] = ablation_results


    plot_attack_success(
        architecture_results,
        architecture
    )

    plot_leakage(
        architecture_results,
        architecture
    )

    plot_ipc(
        architecture_results,
        architecture
    )

    plot_cache_miss_rate(
        architecture_results,
        architecture
    )

    plot_branch_misprediction(
        architecture_results,
        architecture
    )

    plot_memory_latency(
        architecture_results,
        architecture
    )

    plot_ablation(
        ablation_results,
        architecture
    )


input(
    "\nPress ENTER to close all plots..."
)

from experiment import run_experiment

from ablation import run_ablation

from plots import plot_attack_success

from plots import plot_leakage

from plots import plot_ipc

from plots import plot_cache_miss_rate

from plots import plot_branch_misprediction

from plots import plot_memory_latency

from plots import plot_ablation

from excel_report import create_excel_report


all_results = {}

all_ablation = {}


for architecture in [
    "RISCV",
    "X86"
]:

    architecture_results = []

    for mode in [
        "baseline",
        "existing",
        "saldm"
    ]:

        results = run_experiment(
            architecture=architecture,
            mode=mode,
            iterations=100
        )

        architecture_results.extend(
            results
        )

    all_results[
        architecture
    ] = architecture_results


    ablation_results = run_ablation(
        architecture=architecture,
        iterations=100
    )

    all_ablation[
        architecture
    ] = ablation_results


    plot_attack_success(
        architecture_results,
        architecture
    )

    plot_leakage(
        architecture_results,
        architecture
    )

    plot_ipc(
        architecture_results,
        architecture
    )

    plot_cache_miss_rate(
        architecture_results,
        architecture
    )

    plot_branch_misprediction(
        architecture_results,
        architecture
    )

    plot_memory_latency(
        architecture_results,
        architecture
    )

    plot_ablation(
        ablation_results,
        architecture
    )


excel_file = create_excel_report(
    all_results,
    all_ablation
)


print(
    "\nExcel report created:"
)

print(
    excel_file
)


input(
    "\nPress ENTER to close all plots..."
)