class RISCVModel:

    def __init__(self, config):

        self.name = "RISC-V"

        self.pipeline_depth = config["pipeline_depth"]

        self.branch_predictor_size = config["branch_predictor_size"]

        self.l1_cache_size = config["l1_cache_size"]

        self.l1_latency = config["l1_latency"]

        self.l2_cache_size = config["l2_cache_size"]

        self.memory_latency = config["memory_latency"]

    def get_configuration(self):

        return {
            "architecture": self.name,
            "pipeline_depth": self.pipeline_depth,
            "branch_predictor_size": self.branch_predictor_size,
            "l1_cache_size": self.l1_cache_size,
            "l1_latency": self.l1_latency,
            "l2_cache_size": self.l2_cache_size,
            "memory_latency": self.memory_latency
        }