import random
import mergeAlgorithm

rNums = random.sample(range(1, 101), 20)
print(f'rNums: {rNums}')
print(f'mergeNums: {mergeAlgorithm.mSort(rNums)}')
print(f'mergeNums: {mergeAlgorithm.mSort(rNums, asc = False)}')
