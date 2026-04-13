currentWeight = 800
limitWeight = 2200
date = 1

while True :

    date += 1
    currentWeight += 70

    if currentWeight >= 2200:
        break

print('이유식 중단 날짜 : {}일'.format(date))
