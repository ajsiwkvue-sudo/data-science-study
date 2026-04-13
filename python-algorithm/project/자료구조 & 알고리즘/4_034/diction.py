# studentInfo = {}
#
# studentInfo['이름'] = input('이름 입력 : ')
# studentInfo['학년'] = input('학년 입력 : ')
# studentInfo['메일'] = input('메일 입력 : ')
# studentInfo['주소'] = input('주소 입력 : ')
#
# print(f'studentInfo : {studentInfo}')

factorialDic = {}

for i in range(11):
    if i  == 0 :
        factorialDic[i] = 1
    else:
        for j in range(1, i+1):
            factorialDic[j] = factorialDic[j-1] * j
print(f'factorialDic: {factorialDic}')
