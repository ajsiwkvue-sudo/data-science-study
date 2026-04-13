myInfo = {
    '이름' : 'Hong gil dong',
    '나이' : '30',
    '연락처' : '010-0000-0000',
    '주민등록번호' : '999999-9999999',
    '주소' : '대한민국 서울'}

print(myInfo)

deleteItems = ['연락처', '주민등록번호']

for item in deleteItems:
    if item in myInfo:
        del myInfo[item]

print(myInfo)
