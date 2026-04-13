num = int(input('입력 : '))
addSum = 0

for i in range(1, num + 1):
    addSum += i

addSumFormat = format(addSum, ',')
print('합 결과 : {}'.format(addSumFormat))

oddSum = 0

for i in range(1, num + 1):
    if i % 2 != 0:
        oddSum += i

oddSumFormat = format(oddSum, ',')
print('홀수 합 결과 : {}'.format(oddSumFormat))

evenSum = 0

for i in range(1, num + 1):
    if i % 2 == 0:
        evenSum += i

evenSumFormat = format(evenSum, ',')
print('짝수 합 결과 : {}'.format(evenSumFormat))

factorialResult = 1

for i in range(1, num + 1):
    factorialResult *= i

factorialRseultFormat = format(factorialResult, ',')
print('팩토리얼 합 결과 : {}'.format(factorialRseultFormat))