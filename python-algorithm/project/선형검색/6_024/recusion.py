# def greatestCommonDevide(n1, n2):
#
#     maxNum = 0
#     for n in range(1, n1 + 1):
#         if n1 % n == 0 and n2 % n == 0:
#             maxNum = n
#     return maxNum
#
# print(f'greatestCommonDivide : {greatestCommonDevide(82, 32)}')

def gcd(n1, n2):

    if n1 % n2 == 0:
        return n2
    else:
        return gcd(n2, n1 % n2)

print(f'gcd : {gcd(82, 32)}')
print(f'gcd : {gcd(96, 20)}')