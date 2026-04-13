# num1 = int(input('input number : '))
# num2 = int(input('input number : '))
#
# try:
#     print(f'num1 / num2 : {num1 / num2}')
# except Exception as e:
#     print('0으로 나눌 수 없습니다.')
#     print(e)
#
# print(f'num1 * num2 = {num1 * num2}')

# def divCalculator(n1, n2):
#
#     if n2 != 0:
#         print(f' n1 / n2: {n1 / n2}')
#     else:
#         raise Exception('0으로 나눌 수 없습니다.')
#
# num1 = int(input('input number : '))
# num2 = int(input('input number : '))
#
# try:
#     divCalculator(num1, num2)
# except Exception as e:
#     print(f'Exception : {e}')

def sendSMS(msg):

    if len(msg) > 10:
        raise Exception('길이 초과!! MMS전환 후 발송!', 1)
    else:
        print('SMS 발송')

def sendMMS(msg):

    if len(msg) <= 10:
        raise Exception('길이 미달!! SMS전환 후 발송!!', 2)
    else:
        print('MMS 발송!')

msg = input('input message : ')

try:
    sendSMS(msg)

except Exception as e:
    print(f'e : {e.args[0]}')
    print(f'e : {e.args[1]}')

    if e.args[1] == 1:
        sendMMS(msg)
    elif e.args[1] == 2:
        sendSMS(msg)
