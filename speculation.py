class SpeculationEngine:

    def __init__(self):

        self.speculative_instructions = 0

        self.squashed_instructions = 0

        self.correct_predictions = 0

        self.wrong_predictions = 0

    def execute(self, predicted, actual):

        if predicted == actual:

            self.correct_predictions += 1

            return {
                "speculative": False,
                "squashed": False,
                "misprediction": False
            }

        else:

            self.wrong_predictions += 1

            self.speculative_instructions += 1

            self.squashed_instructions += 1

            return {
                "speculative": True,
                "squashed": True,
                "misprediction": True
            }

    def misprediction_rate(self):

        total = self.correct_predictions + self.wrong_predictions

        if total == 0:

            return 0

        return self.wrong_predictions / total