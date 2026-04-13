# def getCombinationCnt(n, r):

    # resultP = 1
    # resultR = 1
    # resultC = 1

#     for i in range(n , n-r, -1):
#         resultP *= i
#
#     for i in range(r, 0, -1):
#         resultR *= i
#
#     resultC = int(resultP / resultR)
#
#     return resultC

from itertools import combinations
def getCombinations(n, r):
    cList = list(combinations(n, r))

    print(f'{len(n)}C{r} : {len(cList)} ')

    for n in  combinations(n, r):
        print(n, end=',')


