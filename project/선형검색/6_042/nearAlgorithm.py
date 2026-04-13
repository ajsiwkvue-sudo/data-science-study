class Top5Players:

    def __init__(self, cs, ns):
        self.currentScore = cs
        self.newScore = ns

    def setAlignScore(self):
        nearIdx = 0
        minNum = 10.0

        for i, s in enumerate(self.currentScore):
            absNum = abs(self.newScore - s)
            if absNum < minNum:
                minNum = absNum
                nearIdx = i

        if self.newScore >= self.currentScore[nearIdx]:
            for i in range(len(self.currentScore) - 1, nearIdx, -1):
                self.currentScore[i] = self.currentScore[i - 1]
            self.currentScore[nearIdx] = self.newScore
        else:
            for i in range(len(self.currentScore) - 1, nearIdx + 1, -1):
                self.currentScore[i] = self.currentScore[i - 1]
            self.currentScore[nearIdx + 1] = self.newScore

    def getFinalTop5Scores(self):
        return self.currentScore