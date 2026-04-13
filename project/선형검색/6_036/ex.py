import random
import selectMode as sm

if __name__ == '__main__':

    nums = random.sample(range(1, 21), 10)

    print(f'not sorted nums : \t{nums}')
    result = sm.sortSelectAlgorithm(nums)
    print(f'sorted nums by ASC : \t{result}')

    print(f'not sorted nums : \t{nums}')
    result = sm.sortSelectAlgorithm(nums, asc = False)
    print(f'sorted nums by DESC : \t{result}')