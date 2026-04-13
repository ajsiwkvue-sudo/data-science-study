# middleScore = int(input('중간 고사 점수 : '))
# finalScore = int(input('기말 고사 점수 : '))
# totalScore = middleScore + finalScore
# avgScore = totalScore / 2
#
# print('총점 : {}, 평균 : {}'.format(totalScore, avgScore))

middleScore = input('중간 고사 점수 : ')
finalScore = input('기말 고사 점수 : ')

if middleScore.isdigit() and finalScore.isdigit():
    middleScore = int(middleScore)
    finalScore = int(finalScore)

    totalScore = middleScore + finalScore
    avgScore = totalScore / 2

    print('총점 : {}, 평균 : {}'.format(totalScore, avgScore))
else:
    print('잘못 입력했습니다.')