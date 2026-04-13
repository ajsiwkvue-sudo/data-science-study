# def recursionFun(n):
#     if n == 1:
#         return n
#
#     return n * recursionFun(n-1)
#
# inputNumber = int(input('input number = '))
# print(recursionFun(inputNumber))

def formatedNumber(n):
    return format(n, ',')

#단리
def singleRateCalculator(m, t, r):
    totalMoney = 0
    totalRateMoney = 0

    for i in range(t):
        totalRateMoney += m * (r * 0.01)
    totalMoney = m + totalRateMoney

    return int(totalMoney)

# 월복리
def multiRateCalculator(m, t, r):
    totalMoney = 0
    totalRateMoney = 0


    t = t * 12 #월로 단위 환산
    rpm = (r / 12) * 0.01 #월로 단위 환산 후 백분율
    totalMoney = m

    for i in range(t):
        totalMoney += totalMoney * rpm

    return int(totalMoney)

money = int(input('예치금 : '))
term = int(input('기간(년) : '))
rate = int(input('연 이율(%): ' ))

print('단리 계산기')
print(formatedNumber(singleRateCalculator(money, term, rate)))
print('월 복리 계산기')
print(formatedNumber(multiRateCalculator(money, term, rate)))