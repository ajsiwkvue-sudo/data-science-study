import random
import bubbleMode

if __name__ == '__main__':
    nums = random.sample(range(1, 21), 10)
    print(f'not sorted nums : {nums}')

    result = bubbleMode.sortByBubbleAlgorithm(nums)
    print(f'sorted nums by ASC: {result}')

    result = bubbleMode.sortByBubbleAlgorithm(nums, asc = False)
    print(f'sorted nums by DESC: {result}')




