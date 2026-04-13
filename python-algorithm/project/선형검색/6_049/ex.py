import minMod

scores = [100, 64, 94, 66, 75, 58, 99, 76, 96, 74,
          54, 73, 88, 70, 68, 50, 95, 89, 69, 98]

# scores_avg = minMod.getAvg(scores)
# scores_min = minMod.getMaxOrMin(scores, maxFlag = True)
# devitaion = minMod.getDeviation(scores_min, scores_avg)
#
# print(f'scores_avg : {scores_avg}')
# print(f'scores_min : {scores_min}')
# print(f'devitaion : {devitaion}')


import mod2
sn = mod2.ScoreManagement(scores)
print(f'score_avg : {sn.getAvgScore()}')
print(f'min_score : {sn.getMinScore()}')
print(f'max_score : {sn.getMaxScore()}')
print(f'min_deviation : {sn.getMinDeviation()}')
print(f'max_deviation : {sn.getMaxDeviation()}')


