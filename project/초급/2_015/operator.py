# allStuCnt = int(input('전체 학생 수 : '))
# stuCntOfGroup = int(input('한 모둠 학생 수 : '))
# groupCnt = allStuCnt // stuCntOfGroup
# overStuCnt = allStuCnt % stuCntOfGroup
# result = divmod(allStuCnt, stuCntOfGroup)
#
# print('전체 학생 수 : {}'.format(allStuCnt))
# print('한 모둠 학생 수 : {}'.format(stuCntOfGroup))
# print('모둠 수 : {}'.format(result[0]))
# print('남는 학생 수 : {}'.format(result[1]))

employee = 123
apple = 4
result = divmod(employee, apple)

print('사과를 나누어 줄 수 있는 최대 직원 수 : {}명'.format(employee // apple))
print('남는 사과 개수 : {}개'.format(employee % apple))
print('사과를 나누어 줄 수 있는 최대 직원 수 : {}명'.format(result[0]))
print('남는 사과 개수 : {}개'.format(result[1]))