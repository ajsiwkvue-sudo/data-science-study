class MaxAlgorithm:

    def __init__(self, ss):
        self.scores = ss
        self.maxScore = 0
        self.maxIdx = 0

    def removeMaxScore(self):
        self.maxScore = self.scores[0]

        for i, n in enumerate(self.scores):
            if n > self.maxScore:
                self.maxScore = n
                self.maxIdx = i
        print(f'self.maxScore : {self.maxScore}')
        print(f'self.maxIdx : {self.maxIdx}')

        self.scores.pop(self.maxIdx)
        print(f'self.scores : {self.scores}')