from arithmetic import basic_operation as bo
from arithmetic import developer_operator as do

from shape import triangle_squre_area as tsa
from shape import circle_area as ca

num1 = float(input('숫자 1 입력 : '))
num2 = float(input('숫자 2 입력 : '))

print(f'{num1} + {num2} = {bo.add(num1, num2)}')
print(f'{num1} - {num2} = {bo.sub(num1, num2)}')
print(f'{num1} * {num2} = {bo.mul(num1, num2)}')
print(f'{num1} / {num2} = {bo.div(num1, num2)}')

print(f'{num1} % {num2} = {do.mod(num1, num2)}')
print(f'{num1} // {num2} = {do.flo(num1, num2)}')
print(f'{num1} ** {num2} = {do.exp(num1, num2)}')

inputW = float(input('가로길이 입력 : '))
inputH = float(input('세로길이 입력 : '))

print(f'삼각형 넓이 : {tsa.calTriangleAre(inputW, inputH)}')
print(f'사각형 넓이 : {tsa.calSqureArea(inputW, inputH)}')

inputRadious = float(input('반지름 입력 : '))
print(f'원의 넓이 : {ca.calCircleArea(inputRadious)}')


