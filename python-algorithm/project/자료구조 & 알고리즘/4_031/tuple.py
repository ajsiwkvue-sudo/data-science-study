# minScore = 60
#
# scores = (
# ('국어', 58),
# ('영어', 77),
# ('수학', 89),
# ('과학', 99),
# ('국사', 50)

# )

# n = 0
# while n < len(scores):
#     if scores[n][1] < minScore:
#         print('과락 과목 : {}, 점수 : {}'.format(scores[n][0], scores[n][1]))
#
#     n += 1

# n = 0
# while n < len(scores):
#     if scores[n][1] >= minScore:
#         n += 1
#         continue
#     print('과락 과목 : {}, 점수 : {}'.format(scores[n][0], scores[n][1]))
#     n += 1


studentCnts = (1, 18), (2, 19), (3, 23), (4, 21), (5, 20), (6, 22), (7, 17)

minClass = 0; maxClass = 0
minCnt = 0; maxCnt = 0

n = 0
while n < len(studentCnts):
    if minCnt == 0 or minCnt > studentCnts[n][1]:
        minClass = studentCnts[n][0]
        minCnt = studentCnts[n][1]

    if maxCnt < studentCnts[n][1]:
        maxClass = studentCnts[n][0]
        maxCnt = studentCnts[n][1]
    n += 1

print('학생 수가 가장 적은 학급 : {}학급({})명'.format(minClass, minCnt))
print('학생 수가 가장 적은 학급 : {}학급({})명'.format(maxClass, maxCnt))