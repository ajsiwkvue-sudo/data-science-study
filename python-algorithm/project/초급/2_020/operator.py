passScore1 = 60
passScore2 = 70

korScore = int(input('국어 점수 : '))
engScore = int(input('영어 점수 : '))
matScore = int(input('수학 점수 : '))

scoreAvg = (korScore + engScore + matScore) / 3
scoreAvgResult = scoreAvg >= passScore2

korResult = korScore >= passScore1
engResult = engScore >= passScore1
matResult = matScore >= passScore1
subjectResult = korResult and engResult and matResult

print('평균 : {}, 결과 : {}'.format(scoreAvg,scoreAvgResult))
print('국어 : {}, 결과 : {}'.format(korScore,korResult))
print('영어 : {}, 결과 : {}'.format(engScore,engResult))
print('수학 : {}, 결과 : {}'.format(matScore,matResult))
print('과락 결과 : {}'.format(subjectResult))
print('최종 결과 : {}'.format(scoreAvgResult and subjectResult))
