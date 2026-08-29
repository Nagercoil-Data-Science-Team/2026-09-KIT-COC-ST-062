ARCHITECTURES = {

    "RISCV": {

        "pipeline_depth": 5,

        "branch_predictor_size": 1024,

        "l1_cache_size": 32768,

        "l1_latency": 2,

        "l2_cache_size": 262144,

        "memory_latency": 100

    },

    "X86": {

        "pipeline_depth": 14,

        "branch_predictor_size": 4096,

        "l1_cache_size": 32768,

        "l1_latency": 1,

        "l2_cache_size": 524288,

        "memory_latency": 80

    }

}