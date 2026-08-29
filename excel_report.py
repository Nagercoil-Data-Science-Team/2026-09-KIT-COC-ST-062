import pandas as pd

import os


def create_excel_report(
    all_results,
    all_ablation,
    filename="results/SALDM_Experimental_Report.xlsx"
):

    os.makedirs(
        "results",
        exist_ok=True
    )

    with pd.ExcelWriter(
        filename,
        engine="openpyxl"
    ) as writer:

        for architecture in [
            "RISCV",
            "X86"
        ]:

            results = all_results[
                architecture
            ]

            dataframe = pd.DataFrame(
                results
            )

            dataframe.to_excel(
                writer,
                sheet_name=
                    architecture
                    + "_Raw",
                index=False
            )

            comparison_rows = []

            for mode in [
                "baseline",
                "existing",
                "saldm"
            ]:

                mode_data = dataframe[
                    dataframe["mode"]
                    == mode
                ]

                comparison_rows.append(
                    {
                        "Architecture":
                            architecture,

                        "Mode":
                            mode,

                        "Attack Success Rate (%)":
                            mode_data[
                                "attack_success"
                            ].mean()
                            * 100,

                        "Average Leakage":
                            mode_data[
                                "leakage"
                            ].mean(),

                        "Detection Rate (%)":
                            mode_data[
                                "detected"
                            ].mean()
                            * 100,

                        "Average IPC":
                            mode_data[
                                "ipc"
                            ].mean(),

                        "Cache Miss Rate (%)":
                            mode_data[
                                "cache_miss_rate"
                            ].mean(),

                        "Branch Misprediction Rate (%)":
                            mode_data[
                                "branch_misprediction_rate"
                            ].mean(),

                        "Memory Latency":
                            mode_data[
                                "memory_latency"
                            ].mean(),

                        "Average Cycles":
                            mode_data[
                                "cycles"
                            ].mean()
                    }
                )

            comparison_df = pd.DataFrame(
                comparison_rows
            )

            comparison_df.to_excel(
                writer,
                sheet_name=
                    architecture
                    + "_Comparison",
                index=False
            )

            ablation_data = pd.DataFrame(
                all_ablation[
                    architecture
                ]
            )

            ablation_data.to_excel(
                writer,
                sheet_name=
                    architecture
                    + "_Ablation",
                index=False
            )

            ablation_summary = []

            for configuration in [
                "Full_SALDM",
                "No_Monitor",
                "No_Detector",
                "No_Protection",
                "No_Selective"
            ]:

                config_data = (
                    ablation_data[
                        ablation_data[
                            "configuration"
                        ]
                        == configuration
                    ]
                )

                ablation_summary.append(
                    {
                        "Architecture":
                            architecture,

                        "Configuration":
                            configuration,

                        "Average Leakage":
                            config_data[
                                "leakage"
                            ].mean(),

                        "Average Overhead (%)":
                            config_data[
                                "overhead"
                            ].mean()
                    }
                )

            ablation_summary_df = (
                pd.DataFrame(
                    ablation_summary
                )
            )

            ablation_summary_df.to_excel(
                writer,
                sheet_name=
                    architecture
                    + "_Ablation_Summary",
                index=False
            )

    return filename