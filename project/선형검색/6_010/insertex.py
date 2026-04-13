import random
import sortex as so

nums = random.sample(range(1, 1000), 100)
print(f'not sorted number : {nums}')

sn = so.SortNumber(nums)

#오름차순
sn.setSort()
sortedNumbers = sn.getSortedNumbers()
print(f'sorted number by ASC: {sortedNumbers}')

#내림차순
sn.isAccending(False)
sn.setSort()
sortedNumbers = sn.getSortedNumbers()
print(f'sorted number by DES: {sortedNumbers}')

#min % max
print(f'sn.getMinNumber : {sn.getMinNumber()}')
print(f'sn.getMaxNumber : {sn.getMaxNumber()}')
