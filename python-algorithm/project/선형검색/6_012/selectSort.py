import random
import sortModule as sm
import copy

scores = random.sample(range(50, 101), 20)
# print(f'scores : {scores}')
# print(f'scores length : {len(scores)}')

print(f'scores : {scores}')
resultA = sm.sortNumber(copy.deepcopy(scores))
print(f'resultA : {resultA}')

print(f'scores : {scores}')
resultD= sm.sortNumber(copy.deepcopy(scores), False)
print(f'resultD : {resultD}')