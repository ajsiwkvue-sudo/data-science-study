import mod

num1 = int(input('input number1 : '))
num2 = int(input('input number2 : '))

ns = mod.NumsSum(num1, num2)
result = ns.sumBewtween()
print(f'result : {result}')

