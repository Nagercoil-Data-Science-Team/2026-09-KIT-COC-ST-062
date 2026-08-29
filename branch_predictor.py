class BranchPredictor:

    def __init__(self):

        self.table = {}

        self.correct = 0

        self.incorrect = 0

    def predict(self, branch_id):

        state = self.table.get(branch_id, 1)

        return state >= 2

    def update(self, branch_id, actual):

        prediction = self.predict(branch_id)

        if prediction == actual:

            self.correct += 1

        else:

            self.incorrect += 1

        state = self.table.get(branch_id, 1)

        if actual:

            state = min(state + 1, 3)

        else:

            state = max(state - 1, 0)

        self.table[branch_id] = state

        return prediction

    def misprediction_rate(self):

        total = self.correct + self.incorrect

        if total == 0:

            return 0

        return self.incorrect / total