class ArchitectureSimulator:

    def __init__(self, architecture, config):

        self.architecture = architecture

        self.pipeline_depth = config["pipeline_depth"]

        self.branch_predictor_size = config["branch_predictor_size"]

        self.l1_cache_size = config["l1_cache_size"]

        self.l1_latency = config["l1_latency"]

        self.l2_cache_size = config["l2_cache_size"]

        self.memory_latency = config["memory_latency"]

    def calculate_memory_latency(self, cache_hit):

        if cache_hit:

            return self.l1_latency

        return self.memory_latency

    def calculate_execution_time(self, instructions):

        base_time = instructions

        pipeline_factor = self.pipeline_depth / 5

        return base_time * pipeline_factor

    def get_configuration(self):

        return {
            "architecture": self.architecture,
            "pipeline_depth": self.pipeline_depth,
            "branch_predictor_size": self.branch_predictor_size,
            "l1_cache_size": self.l1_cache_size,
            "l1_latency": self.l1_latency,
            "l2_cache_size": self.l2_cache_size,
            "memory_latency": self.memory_latency
        }