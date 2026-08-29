class SelectiveMitigation:

    def __init__(self, threshold=0.7):

        self.threshold = threshold

        self.mitigations = 0

        self.normal_operations = 0

    def mitigate(self, risk_score):

        if risk_score >= self.threshold:

            self.mitigations += 1

            return {
                "mitigation": True,
                "action": "BLOCK_SPECULATIVE_ACCESS"
            }

        self.normal_operations += 1

        return {
            "mitigation": False,
            "action": "ALLOW_EXECUTION"
        }

    def mitigation_rate(self):

        total = self.mitigations + self.normal_operations

        if total == 0:

            return 0

        return self.mitigations / total