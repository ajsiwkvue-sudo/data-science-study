# myList = ['마케팅 회의', '회의록 정리', '점심 약속', '월간 업무 보고', '치과 방문', '마트 장보기']
# print('일정 : {}'.format(myList))
#
# removeItem = input('삭제 대상 입력 : ')
# myList.remove(removeItem)
# print('일정 : {}'.format(myList))
#

subjects = ['국어', '영어', '수학', '과학', '국사']
print('시험 과목표 : {}'.format(subjects))

removeSubject = input('삭제 과목명 입력 : ')
while removeSubject in subjects:
    subjects.remove(removeSubject)
print('시험 과목표 : {}'.format(subjects))
