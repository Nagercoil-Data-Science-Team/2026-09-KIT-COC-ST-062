class IndirectBranchPredictor:

    def __init__(self):

        self.targets = {}

    def train(self, branch_id, target):

        self.targets[branch_id] = target

    def predict(self, branch_id):

        return self.targets.get(branch_id, "safe_target")


class SpectreV2Simulation:

    def __init__(self, cache, speculation_engine):

        self.cache = cache

        self.speculation = speculation_engine

        self.predictor = IndirectBranchPredictor()

        self.secret = 42

        self.secret_address = self.secret * 64

    def train_target(self):

        for _ in range(20):

            self.predictor.train(
                "indirect_branch",
                "wrong_target"
            )

    def attack(self):

        predicted_target = self.predictor.predict(
            "indirect_branch"
        )

        actual_target = "safe_target"

        wrong_target = predicted_target != actual_target

        speculative = self.speculation.execute(
            predicted_target,
            actual_target
        )

        if speculative:

            result = self.cache.access(
                self.secret_address
            )

            return {
                "attack": "Spectre-V2",
                "predicted_target": predicted_target,
                "actual_target": actual_target,
                "wrong_target": wrong_target,
                "speculative_execution": True,
                "cache_hit": result["hit"],
                "latency": result["latency"],
                "leakage": True
            }

        return {
            "attack": "Spectre-V2",
            "predicted_target": predicted_target,
            "actual_target": actual_target,
            "wrong_target": wrong_target,
            "speculative_execution": False,
            "cache_hit": False,
            "latency": 0,
            "leakage": False
        }