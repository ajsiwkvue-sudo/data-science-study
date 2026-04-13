# 두 수를 입력받아 operator 모듈을 사용해서 덧셈, 뺄셈, 곱셈, 나눗셈 결과를 출력해봐.
# 예: operator.add(), operator.sub(), operator.mul(), operator.truediv()

import operator
num1 = 10
num2 = 5

print('{} + {} : {}'.format(num1,num2,operator.add(num1,num2)))
print('{} - {} : {}'.format(num1,num2,operator.sub(num1,num2)))
print('{} * {} : {}'.format(num1,num2,operator.mul(num1,num2)))
print('{} / {} : {}'.format(num1,num2,operator.truediv(num1,num2)))
print('-' * 10)
# 1부터 5까지의 곱을 구해봐.
# *= 복합 연산자를 사용해서 풀어야 해.
total = 1
num = 1
total *= num
print('{} * {} : {}'.format(1, num, total))
num = 2
total *= num
print('{} * {} : {}'.format(2, num, total))
num = 3
total *= num
print('{} * {} : {}'.format(3, num, total))
print('-' * 10)
# 사용자로부터 숫자를 입력받고, 이 숫자에 대해 다음 연산을 순서대로 수행하고 결과를 출력해봐.
# 1. 10을 더한다
# 2. 2로 나눈다 (정수 나눗셈, //)
# 3. 3을 곱한다
num1 = int(input('숫자 입력 : '))
print('{} + {} : {}'.format(num1,10,num1+10))
num2 = num1 + 10
print('{} // {} : {}'.format(num2,2,num2//2))
print('{} // {} : {}'.format(num2,2,operator.floordiv(num2,2)))
num3 = num2//2
print('{} * {} : {}'.format(num3,3,num3*3))
print('{} * {} : {}'.format(num3,3,operator.mul(num3,3)))
# 복합 연산자만 써서 해결할 것!
print('-' * 10)
# 사용자에게 두 숫자와 연산자(+ - * /)를 입력받고,
# operator 모듈을 사용해서 결과를 출력해주는 계산기 만들어봐.
# 힌트: 연산자 문자열에 따라 operator 모듈의 함수를 딕셔너리로 연결할 수 있어!

num1 = int(input('숫자 입력 : '))
num2 = int(input('숫자 입력 : '))
oper = (input('연산자 입력 : '))

ops = {
    '+': operator.add,
    '-': operator.sub,
    '*': operator.mul,
    '/': operator.truediv
}
if oper in ops:
    result = ops[oper](num1,num2)
    print(f'{num1}{oper}{num2} = {result}')
else:
    print('지원하지 않는 연산자입니다.')

