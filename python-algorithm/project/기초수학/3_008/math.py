ship1 = 3; ship2 = 4; ship3 = 5
maxDay = 0

for i in range(1, ship1 + 1):
    if ship1 % i == 0 and ship2 % i == 0:
        maxDay = i

print('최대공약수 : {}'.format(maxDay))

minDay = (ship1 * ship2) // maxDay
print('최소공배수 : {}'.format(minDay))

newDay = minDay
for i in range(1, min(ship3, newDay) + 1):
    if newDay % i == 0 and ship3 % i == 0:
        maxDay = i

print('최대공약수 : {}'.format(maxDay))

minDay = (ship3 * newDay) // maxDay
print('최소공배수 : {}'.format(minDay))