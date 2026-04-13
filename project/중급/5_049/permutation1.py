import itertools


def getPermutationCnt(n, r, logPrint = True):

    result = 1

    for n in range(n, (n-r), -1):
        if logPrint: print('n:{}'.format(n))
        result = result * n

    return result

from itertools import permutations

def getPermutations(n, r):

    pList = list(permutations(n, r))
    print(f'{len(n)}P{r} 개수 : {len(pList)}')

    for n in permutations(n, r):
        print(n, end=', ')