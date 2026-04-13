import random
import operator

rlnt = random.randint(10, 100)
num1 = operator.floordiv(rlnt,10)
num2 = operator.mod(rlnt,10)

print('난수 : {}'.format(rlnt))
print('십의 자리 : {}'.format(num1))
print('일의 자리 : {}'.format(num2))

print('십의 자리는 3의 배수이다. : {}'.format(operator.mod(num1,3) ==0))
print('일의 자리는 3의 배수이다. : {}'.format(operator.mod(num2,3) ==0))