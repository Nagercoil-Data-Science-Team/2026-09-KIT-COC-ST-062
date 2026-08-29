import matplotlib.pyplot as plt

import numpy as np

import os


plt.rcParams["font.family"] = "Times New Roman"

plt.rcParams["font.size"] = 18

plt.rcParams["font.weight"] = "bold"


COLORS = {

    "baseline": "red",

    "existing": "blue",

    "saldm": "green",

    "Full_SALDM": "green",

    "No_Monitor": "orange",

    "No_Detector": "purple",

    "No_Protection": "brown",

    "No_Selective": "magenta"
}


def save_plot(
    filename
):

    plt.savefig(
        filename,
        dpi=1000,
        bbox_inches="tight"
    )

    plt.show(block=False)


def plot_attack_success(
    results,
    architecture,
    output_dir="results/plots"
):

    os.makedirs(
        output_dir,
        exist_ok=True
    )

    plt.figure(
        figsize=(10, 8)
    )

    for mode in [
        "baseline",
        "existing",
        "saldm"
    ]:

        data = [
            r for r in results
            if r["mode"] == mode
        ]

        success = [
            r["attack_success"] * 100
            for r in data
        ]

        window = 10

        if len(success) >= window:

            moving = np.convolve(
                success,
                np.ones(window) / window,
                mode="valid"
            )

            x = range(
                window,
                len(success) + 1
            )

            plt.plot(
                x,
                moving,
                color=COLORS[mode],
                linewidth=2.5,
                label=mode.upper()
            )

    plt.xlabel(
        "Experiment Iteration",
        fontsize=18,
        fontweight="bold"
    )

    plt.ylabel(
        "Attack Success Rate (%)",
        fontsize=18,
        fontweight="bold"
    )

    plt.title(
        architecture
        + " - Attack Success Rate",
        fontsize=18,
        fontweight="bold"
    )

    plt.xticks(
        fontsize=18,
        fontweight="bold"
    )

    plt.yticks(
        fontsize=18,
        fontweight="bold"
    )

    plt.legend(
        fontsize=16,
        prop={
            "family": "Times New Roman",
            "weight": "bold"
        }
    )

    plt.grid(False)

    plt.tight_layout()

    save_plot(
        os.path.join(
            output_dir,
            architecture
            + "_Attack_Success_Rate.png"
        )
    )

    plt.close()


def plot_leakage(
    results,
    architecture,
    output_dir="results/plots"
):

    os.makedirs(
        output_dir,
        exist_ok=True
    )

    plt.figure(
        figsize=(10, 8)
    )

    for mode in [
        "baseline",
        "existing",
        "saldm"
    ]:

        data = [
            r for r in results
            if r["mode"] == mode
        ]

        leakage = [
            r["leakage"]
            for r in data
        ]

        plt.plot(
            range(
                1,
                len(leakage) + 1
            ),
            leakage,
            color=COLORS[mode],
            linewidth=2.5,
            label=mode.upper()
        )

    plt.xlabel(
        "Experiment Iteration",
        fontsize=18,
        fontweight="bold"
    )

    plt.ylabel(
        "Leakage Score",
        fontsize=18,
        fontweight="bold"
    )

    plt.title(
        architecture
        + " - Leakage Behaviour",
        fontsize=18,
        fontweight="bold"
    )

    plt.xticks(
        fontsize=18,
        fontweight="bold"
    )

    plt.yticks(
        fontsize=18,
        fontweight="bold"
    )

    plt.legend(
        fontsize=16,
        prop={
            "family": "Times New Roman",
            "weight": "bold"
        }
    )

    plt.grid(False)

    plt.tight_layout()

    save_plot(
        os.path.join(
            output_dir,
            architecture
            + "_Leakage.png"
        )
    )

    plt.close()


def plot_ipc(
    results,
    architecture,
    output_dir="results/plots"
):

    os.makedirs(
        output_dir,
        exist_ok=True
    )

    plt.figure(
        figsize=(10, 8)
    )

    for mode in [
        "baseline",
        "existing",
        "saldm"
    ]:

        data = [
            r for r in results
            if r["mode"] == mode
        ]

        ipc = [
            r["ipc"]
            for r in data
        ]

        plt.plot(
            range(
                1,
                len(ipc) + 1
            ),
            ipc,
            color=COLORS[mode],
            linewidth=2.5,
            label=mode.upper()
        )

    plt.xlabel(
        "Experiment Iteration",
        fontsize=18,
        fontweight="bold"
    )

    plt.ylabel(
        "Instructions Per Cycle (IPC)",
        fontsize=18,
        fontweight="bold"
    )

    plt.title(
        architecture
        + " - IPC Comparison",
        fontsize=18,
        fontweight="bold"
    )

    plt.xticks(
        fontsize=18,
        fontweight="bold"
    )

    plt.yticks(
        fontsize=18,
        fontweight="bold"
    )

    plt.legend(
        fontsize=16,
        prop={
            "family": "Times New Roman",
            "weight": "bold"
        }
    )

    plt.grid(False)

    plt.tight_layout()

    save_plot(
        os.path.join(
            output_dir,
            architecture
            + "_IPC.png"
        )
    )

    plt.close()


def plot_cache_miss_rate(
    results,
    architecture,
    output_dir="results/plots"
):

    os.makedirs(
        output_dir,
        exist_ok=True
    )

    plt.figure(
        figsize=(10, 8)
    )

    for mode in [
        "baseline",
        "existing",
        "saldm"
    ]:

        data = [
            r for r in results
            if r["mode"] == mode
        ]

        values = [
            r["cache_miss_rate"]
            for r in data
        ]

        plt.plot(
            range(
                1,
                len(values) + 1
            ),
            values,
            color=COLORS[mode],
            linewidth=2.5,
            label=mode.upper()
        )

    plt.xlabel(
        "Experiment Iteration",
        fontsize=18,
        fontweight="bold"
    )

    plt.ylabel(
        "Cache Miss Rate (%)",
        fontsize=18,
        fontweight="bold"
    )

    plt.title(
        architecture
        + " - Cache Miss Rate",
        fontsize=18,
        fontweight="bold"
    )

    plt.xticks(
        fontsize=18,
        fontweight="bold"
    )

    plt.yticks(
        fontsize=18,
        fontweight="bold"
    )

    plt.legend(
        fontsize=16,
        prop={
            "family": "Times New Roman",
            "weight": "bold"
        }
    )

    plt.grid(False)

    plt.tight_layout()

    save_plot(
        os.path.join(
            output_dir,
            architecture
            + "_Cache_Miss_Rate.png"
        )
    )

    plt.close()


def plot_branch_misprediction(
    results,
    architecture,
    output_dir="results/plots"
):

    os.makedirs(
        output_dir,
        exist_ok=True
    )

    plt.figure(
        figsize=(10, 8)
    )

    for mode in [
        "baseline",
        "existing",
        "saldm"
    ]:

        data = [
            r for r in results
            if r["mode"] == mode
        ]

        values = [
            r["branch_misprediction_rate"]
            for r in data
        ]

        plt.plot(
            range(
                1,
                len(values) + 1
            ),
            values,
            color=COLORS[mode],
            linewidth=2.5,
            label=mode.upper()
        )

    plt.xlabel(
        "Experiment Iteration",
        fontsize=18,
        fontweight="bold"
    )

    plt.ylabel(
        "Branch Misprediction Rate (%)",
        fontsize=18,
        fontweight="bold"
    )

    plt.title(
        architecture
        + " - Branch Misprediction",
        fontsize=18,
        fontweight="bold"
    )

    plt.xticks(
        fontsize=18,
        fontweight="bold"
    )

    plt.yticks(
        fontsize=18,
        fontweight="bold"
    )

    plt.legend(
        fontsize=16,
        prop={
            "family": "Times New Roman",
            "weight": "bold"
        }
    )

    plt.grid(False)

    plt.tight_layout()

    save_plot(
        os.path.join(
            output_dir,
            architecture
            + "_Branch_Misprediction.png"
        )
    )

    plt.close()


def plot_memory_latency(
    results,
    architecture,
    output_dir="results/plots"
):

    os.makedirs(
        output_dir,
        exist_ok=True
    )

    plt.figure(
        figsize=(10, 8)
    )

    for mode in [
        "baseline",
        "existing",
        "saldm"
    ]:

        data = [
            r for r in results
            if r["mode"] == mode
        ]

        values = [
            r["memory_latency"]
            for r in data
        ]

        plt.plot(
            range(
                1,
                len(values) + 1
            ),
            values,
            color=COLORS[mode],
            linewidth=2.5,
            label=mode.upper()
        )

    plt.xlabel(
        "Experiment Iteration",
        fontsize=18,
        fontweight="bold"
    )

    plt.ylabel(
        "Memory Access Latency",
        fontsize=18,
        fontweight="bold"
    )

    plt.title(
        architecture
        + " - Memory Access Latency",
        fontsize=18,
        fontweight="bold"
    )

    plt.xticks(
        fontsize=18,
        fontweight="bold"
    )

    plt.yticks(
        fontsize=18,
        fontweight="bold"
    )

    plt.legend(
        fontsize=16,
        prop={
            "family": "Times New Roman",
            "weight": "bold"
        }
    )

    plt.grid(False)

    plt.tight_layout()

    save_plot(
        os.path.join(
            output_dir,
            architecture
            + "_Memory_Latency.png"
        )
    )

    plt.close()


def plot_ablation(
    results,
    architecture,
    output_dir="results/plots"
):

    os.makedirs(
        output_dir,
        exist_ok=True
    )

    plt.figure(
        figsize=(10, 8)
    )

    configurations = [

        "Full_SALDM",

        "No_Monitor",

        "No_Detector",

        "No_Protection",

        "No_Selective"
    ]

    for configuration in configurations:

        data = [
            r for r in results
            if r["configuration"]
            == configuration
        ]

        leakage = [
            r["leakage"]
            for r in data
        ]

        plt.plot(
            range(
                1,
                len(leakage) + 1
            ),
            leakage,
            color=COLORS[
                configuration
            ],
            linewidth=2.5,
            label=configuration
        )

    plt.xlabel(
        "Experiment Iteration",
        fontsize=18,
        fontweight="bold"
    )

    plt.ylabel(
        "Leakage Score",
        fontsize=18,
        fontweight="bold"
    )

    plt.title(
        architecture
        + " - SALDM Ablation Analysis",
        fontsize=18,
        fontweight="bold"
    )

    plt.xticks(
        fontsize=18,
        fontweight="bold"
    )

    plt.yticks(
        fontsize=18,
        fontweight="bold"
    )

    plt.legend(
        fontsize=14,
        prop={
            "family": "Times New Roman",
            "weight": "bold"
        }
    )

    plt.grid(False)

    plt.tight_layout()

    save_plot(
        os.path.join(
            output_dir,
            architecture
            + "_SALDM_Ablation.png"
        )
    )

    plt.close()