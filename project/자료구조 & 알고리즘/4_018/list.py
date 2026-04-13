# students = ['홍길동', '박찬호', '이용규', '강호동', '박승철', '강호동', '김지은']
# print('students : {}'.format(students))
#
# searchIdx = students.index('강호동',2, 6)
# print('searchIdx : {}'.format(searchIdx))
#

import random

sampleList = random.sample(range(1, 11), 10)

selectIdx = int(input('숫자 7의 위치 입력 : '))
searchIdx = sampleList.index(selectIdx)

if searchIdx == selectIdx:
    print('빙고')
else:
    print('ㅜㅜ')

print('sampleList : {}'.format(sampleList))
print('searchIdx : {}'.format(searchIdx))