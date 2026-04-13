import random

rNum1 = random.randint(100,1000)
rNum2 = random.randint(100,1000)
print(f'rNum1 : {rNum1}')
print(f'rNum2 : {rNum2}')

maxNum = 0

for num in range(1, (min(rNum1, rNum2)+1)):
    if rNum1 % num == 0 and rNum2 % num == 0:
        print(f'공약수 : {num}')
        maxNum = num
print(f'최대공약수 : {maxNum}')

minNum = (rNum1 * rNum2) // maxNum
print(f'최소공배수 : {minNum}')
