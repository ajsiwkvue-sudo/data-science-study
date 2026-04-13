inputNum = int(input('1보다 큰 정수 입력 : '))
listA = []
listB = []

for number in range(2, inputNum + 1):
    flag = True

    for n in range(2, number):
        if number % n == 0:
            flag = False
            break
    if flag:
        listB.append(number)

print(listB)