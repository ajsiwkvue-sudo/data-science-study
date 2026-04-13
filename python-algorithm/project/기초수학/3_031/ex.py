import random

rNum = random.randint(100, 1000)
print('rNum = {}'.format(rNum))

for n in range(1, rNum + 1):

    soinsuFlag = 0


    if rNum % n == 0:
        print('약수 : {}'.format(n))
        soinsuFlag += 1

    if n != 1:
        flag = True
        for i in range(2, n):
            if n % i == 0:
                flag = False
                break

        if flag:
            print(f'소수 : {n}')
            soinsuFlag += 1

    if soinsuFlag >= 2 :
        print(f'소인수 : {n}')