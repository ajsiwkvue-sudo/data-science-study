numN = int(input('numN 입력 : '))
numR = int(input('numR 입력 : '))

resultP = 1
resultR = 1
resultC = 1

for i in range(numN, numN - numR, -1):
    resultP *= i
print('resultP : {}'.format(resultP))

for i in range(numR, 1, -1):
    resultR *= i
print('resultR : {}'.format(resultR))

resultC = int(resultP / resultR)
print('recultC : {}'.format(resultC))

result = (1/resultC) * 100
print('result : {}%'.format(round(result),2))
