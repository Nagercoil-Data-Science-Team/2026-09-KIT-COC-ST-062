class SpeculationMonitor:

    def __init__(self):

        self.speculation_score = 0

        self.mispredictions = 0

        self.speculative_accesses = 0

        self.training_events = 0

        self.sensitive_accesses = 0

    def observe(
        self,
        misprediction,
        speculative_access,
        repeated_training=False,
        sensitive_access=False
    ):

        if misprediction:

            self.mispredictions += 1

            self.speculation_score += 1

        if speculative_access:

            self.speculative_accesses += 1

            self.speculation_score += 2

        if repeated_training:

            self.training_events += 1

            self.speculation_score += 1

        if sensitive_access:

            self.sensitive_accesses += 1

            self.speculation_score += 2

        return self.speculation_score

    def reset(self):

        self.speculation_score = 0

        self.mispredictions = 0

        self.speculative_accesses = 0

        self.training_events = 0

        self.sensitive_accesses = 0

    def get_statistics(self):

        return {
            "speculation_score": self.speculation_score,
            "mispredictions": self.mispredictions,
            "speculative_accesses": self.speculative_accesses,
            "training_events": self.training_events,
            "sensitive_accesses": self.sensitive_accesses
        }