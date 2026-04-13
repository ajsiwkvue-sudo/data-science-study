class NumsSum:

    def __init__(self, n1, n2):
        self.bigNum = 0
        self.smallNum = 0
        self.setN1N2(n1, n2)

    def setN1N2(self, n1, n2):
        self.bigNum = n1
        self.smallNum = n2

        if n1 < n2:
            self.bigNum = n2
            self.smallNum = n1


    def addNum(self, n):
        if n <= 1:
            return n
        return n + self.addNum(n-1)

    def sumBewtween(self):
        return self.addNum(self.bigNum - 1) - self.addNum(self.smallNum)

