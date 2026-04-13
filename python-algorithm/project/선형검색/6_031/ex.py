import lineMod
import random

if __name__ == '__main__':

    rNums = random.sample(range(1, 21), 10)
    searchNum = int(input('input Num : '))

    resultIdx = lineMod.searchNumberByLineAlgorithm(rNums, searchNum)

    if resultIdx == -1:
        print(f'No Result found')
        print(f'searchResultIdx : {resultIdx}')

    else:
        print('>>> search Results <<<')
        print(f'searchResultIdx : {resultIdx}')
        print(f'search result Number : {rNums[resultIdx]}')