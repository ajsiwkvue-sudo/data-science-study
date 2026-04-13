import random
import rankMode

if __name__ == '__main__':

    nums = random.sample(range(50, 101), 20)
    sNums = rankMode.rankAlgorithm(nums)
    print(f'sNums : {sNums}')
