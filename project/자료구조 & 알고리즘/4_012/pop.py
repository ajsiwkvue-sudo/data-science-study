# students = ['홍길동', '박찬호', '이용규', '박승철', '김지은']
# print('students : {}.'.format(students))
# print('students length : {}'.format(len(students)))
#
# students.pop()
# print('students : {}.'.format(students))
# print('students length : {}'.format(len(students)))
#
#
# students = ['홍길동', '박찬호', '이용규', '박승철', '김지은']
# print('students : {}.'.format(students))
# print('students length : {}'.format(len(students)))
#
# students.pop(3)
# print('students : {}.'.format(students))
# print('students length : {}'.format(len(students)))

playerScores = [9.5, 8.9, 9.2, 9.8, 8.8, 9.0]
print(playerScores)

minScore = 0; maxScore = 0
minScoreIdx = 0; maxScoreIdx = 0

for idx, score in enumerate(playerScores):
    if idx == 0 or minScore > score :
        minScoreIdx = idx
        minScore = score

print('minScore : {}, minScoreIdx : {}'.format(minScore, minScoreIdx))
playerScores.pop(minScoreIdx)

for idx, score in enumerate(playerScores):
    if maxScore < score :
        maxScoreIdx = idx
        maxScore = score

print('minScore : {}, minScoreIdx : {}'.format(maxScore, maxScoreIdx))
playerScores.pop(maxScoreIdx)
print(playerScores)
