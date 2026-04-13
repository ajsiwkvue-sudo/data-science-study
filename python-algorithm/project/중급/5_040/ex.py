def add(n1, n2):
    return n1 + n2

def sub(n1, n2):
    return n1 - n2

def mul(n1, n2):
    return n1 * n2

def div(n1, n2):
    return n1 / n2

def mod(n1, n2):
    return n1 % n2

def floor(n1, n2):
    return n1 // n2

def exp(n1, n2):
    return n1 ** n2

while True:
    print('-' * 60)
    selectNum = input('1.덧셈, 2.뺄셈, 3.곱셈, 4.나눗셈, 5.나머지, 6. 몫, 7.제곱순, 8.종료.')

    if selectNum == '8':
        print('종료')
        break

    num1 = float(input('첫 번째 숫자 입력 : '))
    num2 = float(input('두 번째 숫자 입력 : '))

    if selectNum == '1':
        print(f'덧셈 : {add(num1, num2)}')
    elif selectNum == '2':
        print(f'뺄셈 : {sub(num1, num2)}')
    elif selectNum == '3':
        print(f'곱셈 : {mul(num1, num2)}')
    elif selectNum == '4':
        print(f'나눗셈 : {div(num1, num2)}')
    elif selectNum == '5':
        print(f'나머지 : {mod(num1, num2)}')
    elif selectNum == '6':
        print(f'몫 : {floor(num1, num2)}')
    elif selectNum == '7':
        print(f'제곱순 : {exp(num1, num2)}')
    else:
        print('종료')
    print('-' * 60)
    print('-' * 60)


