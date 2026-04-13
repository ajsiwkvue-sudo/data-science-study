message =  input('메시지 입력 : ')

if len(message) <= 50:
    print('SMS 발송!!')
    print('메시지 길이 : {}'.format(len(message)))
    print('메시지 발송 요금 : 50원')
else:
    print('MMS 발송!!')
    print('메시지 길이 : {}'.format(len(message)))
    print('메시지 발송 요금 : 100원')

