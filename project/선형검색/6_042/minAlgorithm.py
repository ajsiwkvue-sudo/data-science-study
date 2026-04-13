class MinAlgorithm:

    def __init__(self, ss):
        self.scores = ss
        self.minScore = 0
        self.minIdx = 0

    def removeMinScore(self):
        self.minScore = self.scores[0]

        for i, n in enumerate(self.scores):
            if n < self.minScore:
                self.minScore = n
                self.minIdx = i
        print(f'self.maxScore : {self.minScore}')
        print(f'self.maxIdx : {self.minIdx}')

        self.scores.pop(self.minIdx)
        print(f'self.scores : {self.scores}')