#an = (3n^2 - 2n + 4) / 2

inputA1 = int(input('a1 입력 : '))
inputN = int(input('an 입력 : '))

valueN = ((3 * inputN ** 2) - (3 * inputN) + 4) / 2
print('a수열 {}번째 항의 값 : {}'.format(inputN, int(valueN)))
