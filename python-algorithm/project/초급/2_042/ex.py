# import datetime
#
# today = datetime.date.today()
#
# myAge = input('나의 나이 : ')
#
# if myAge.isdigit():
#
#     afterAge = 100 - int(myAge)
#     myHundred = today.year + afterAge
#
#     print('{}년({}년후)에 100살!!'.format(myHundred, afterAge))
#
# else:
#     print('잘 못 입력했습니다.')

# 사용자로부터 생년월일 8자리를 문자열로 입력받아 다음 조건을 모두 만족하면
#   길이는 정확히 8자리여야 한다.
#   숫자로만 이루어져야 한다.
#   실제 존재하는 날짜여야 한다.
# 출생일은 YYYY년 MM월 DD일입니다.
# 형식으로 출력하고, 하나라도 틀리면 잘못된 입력입니다.를 출력하시오.

import datetime

birth = input('생년월일 8자리 입력 : ')

if birth.isdigit() and len(birth) == 8:
    year = int(birth[:4])
    month = int(birth[4:6])
    day = int(birth[6:8])

    try:
        date = datetime.date(year, month, day)
        print(f'출생일은 {year}년 {month}월 {day}일 입니다')
    except ValueError:
        print('잘못된 입력입니다')
else:
    print('잘못된 입력입니다')