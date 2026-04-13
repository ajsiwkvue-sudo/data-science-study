# def facFun1(n):
#
#     fac = 1
#     for n in range(1, n + 1):
#         fac *= n
#
#     return fac
#
# inputN = int(input('n 입력 : '))
# print(f'{inputN}! : {facFun1(inputN)}')

# def facFun2(n):
#
#     if n == 1:
#         return n
#
#     return n * facFun2(n - 1)
#
# inputN = int(input('n 입력 : '))
# print(f'{inputN}! : {facFun2(inputN)}')

import math

inputN = int(input('n 입력 : '))
print(f'{inputN}! : {math.factorial(inputN)}')