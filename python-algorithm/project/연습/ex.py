# scores = {'kor': 88, 'eng': 55, 'mat': 85, 'sci': 57, 'his': 82}
#
# minScore = 60
# fDic = {}
#
# for key in scores:
#     if scores[key] < minScore:
#         fDic[key] = scores[key]
#
# print('60점 미만인 과목 : {}'.format(fDic))
# print('재시험 과목의 갯수 : {}'.format(len(fDic)))

scores = {'kor': 88, 'eng': 55, 'mat': 85, 'sci': 57, 'his': 82}

minScore = 100; maxScore = 0
minScoreKey = 0; maxScoreKey = 0

for score in scores:
    if scores[score] < minScore:
        minScore = scores[score]
        minScoreKey = score

    if scores[score] > maxScore:
        maxScore = scores[score]
        maxScoreKey = score

print('최저점: : {} {}'.format(minScoreKey, minScore))
print('최고점 : {} {}'.format(maxScoreKey, maxScore))



