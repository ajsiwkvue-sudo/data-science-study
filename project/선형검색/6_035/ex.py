import random
import insertMode as im

if __name__ == '__main__':

    nums = random.sample(range(1, 21), 10)

    print(f'not sorted nums : \n{nums}')
    result = im.sortInsertAlgorithm(nums)
    print(f'sorted nums by ASC: \n{result}')

    print(f'not sorted nums : \n{nums}')
    result = im.sortInsertAlgorithm(nums, asc = False)
    print(f'sorted nums by DESC : \n{result}')
