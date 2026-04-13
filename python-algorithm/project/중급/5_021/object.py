class TemCls:

    def __init__(self, n, s):
        self.number = n
        self.str = s

    def printClasInfo(self):
        print(f'self.number = {self.number}')
        print(f'self.str = {self.str}')

#얕은 복사
# tc1 = TemCls(10, 'Hello')
# tc2 = tc1
#
# tc1.printClasInfo()
# tc2.printClasInfo()
#
# tc2.number = 3.14
# tc2.str = 'Bye'
# tc1.printClasInfo()
# tc2.printClasInfo()

#깊은 복사
# import copy
#
# tc1 = TemCls(10, 'Hello')
# tc2 = copy.copy(tc1)
#
# tc1.printClasInfo()
# tc2.printClasInfo()
#
# tc2.number = 20
# tc2.str = 'Bye'
# tc1.printClasInfo()
# tc2.printClasInfo()

import copy

scores = [9, 8, 5, 7, 6, 10]
scoresCopy = []

# scoresCopy = scores
# print(f'id(scores): {id(scores)}')
# print(f'id(scresCopy): {id(scresCopy)}')

# for s in scores:
#     scoresCopy.append(s)
#
# print(f'id(scores): {id(scores)}')
# print(f'id(scoresCopy): {id(scoresCopy)}')

# scoresCopy.extend(scores)
# print(f'id(scores): {id(scores)}')
# print(f'id(scoresCopy): {id(scoresCopy)}')

# scoresCopy = scores.copy()
# print(f'id(scores): {id(scores)}')
# print(f'id(scoresCopy): {id(scoresCopy)}')

# scoresCopy = scores[:]
# print(f'id(scores): {id(scores)}')
# print(f'id(scoresCopy): {id(scoresCopy)}')
