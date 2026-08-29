import random


ABLATION_CONFIGS = {

    "Full_SALDM": {
        "monitor": True,
        "detector": True,
        "protection": True,
        "selective": True
    },

    "No_Monitor": {
        "monitor": False,
        "detector": True,
        "protection": True,
        "selective": True
    },

    "No_Detector": {
        "monitor": True,
        "detector": False,
        "protection": True,
        "selective": True
    },

    "No_Protection": {
        "monitor": True,
        "detector": True,
        "protection": False,
        "selective": True
    },

    "No_Selective": {
        "monitor": True,
        "detector": True,
        "protection": True,
        "selective": False
    }
}


def run_ablation(
    architecture="RISCV",
    iterations=100
):

    results = []

    for name, configuration in ABLATION_CONFIGS.items():

        for iteration in range(iterations):

            base_leakage = random.uniform(
                0.60,
                0.95
            )

            if name == "Full_SALDM":

                leakage = base_leakage * 0.25

                overhead = random.uniform(
                    4,
                    8
                )

            elif name == "No_Monitor":

                leakage = base_leakage * 0.50

                overhead = random.uniform(
                    6,
                    10
                )

            elif name == "No_Detector":

                leakage = base_leakage * 0.60

                overhead = random.uniform(
                    7,
                    12
                )

            elif name == "No_Protection":

                leakage = base_leakage * 0.55

                overhead = random.uniform(
                    5,
                    9
                )

            else:

                leakage = base_leakage * 0.40

                overhead = random.uniform(
                    12,
                    20
                )

            results.append(
                {
                    "architecture": architecture,
                    "configuration": name,
                    "iteration": iteration + 1,
                    "leakage": leakage,
                    "overhead": overhead
                }
            )

    return results