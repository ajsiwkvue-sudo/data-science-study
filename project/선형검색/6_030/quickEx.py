import random as rd
import sortMode as sm

rNums = rd.sample(range(1, 100), 10)
print(f'not sorted rNums = {rNums}')
print(f'sorted rNums = {sm.qSort(rNums, asc = True)}')
print(f'sorted rNums = {sm.qSort(rNums, asc = False)}')
