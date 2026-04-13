import random
import maxMode

if __name__ == '__main__':

    nums = []
    for n in range(30):
        nums.append(random.randint(1, 50))

    print(f'nums: \n {nums}')
    ma = maxMode.MaxAlgorithm(nums)
    print(f'ma.getMaxNum: {ma.getMaxNum()}')
    print(f'ma.getMaxNumCnt : {ma.getMaxNumCnt()}')
