import operator
passScore1 = 60
passScore2 = 70

kor = int(input('국어점수 : '))
eng = int(input('영어점수 : '))
mat = int(input('수학점수 : '))

totalScore = kor + eng + mat
totalAvgScore = (kor + eng + mat) / 3


print('국어 : PASS') if operator.ge(passScore1, totalScore) else print('국어 : FAIL')
