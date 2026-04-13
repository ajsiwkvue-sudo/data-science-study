minScore = 60
# scores = (('국어', 58),
#           ('영어', 77),
#           ('수학', 89),
#           ('과학', 99),
#           ('국사', 50))

# for item in scores:
#     if item[1] < minScore:
#         print('과락 과목 : {}, 점수 : {}'.format(item[0], item[1]))

# for subject, score in scores:
#     if score < minScore:
#         print('과락 과목 : {}, 점수 : {}'.format(subject, score))

# for subject, score in scores:
#     if score >= minScore:
#         continue
#     else:
#         print('과락 과목 : {}, 점수 : {}'.format(subject, score))

# korScore = int(input('국어 점수 : '))
# engScore = int(input('영어 점수 : '))
# matScore = int(input('수학 점수 : '))
# sciScore = int(input('과학 점수 : '))
# hisScore = int(input('국사 점수 : '))
#
# scores = (
#     ('국어', korScore),
#     ('영어', engScore),
#     ('수학', matScore),
#     ('과학', sciScore),
#     ('국사', hisScore))
#
# for subject, score in scores:
#     if score < minScore:
#         print('과락 과목 : {}, 점수 : {}'.format(subject, score))

studentCnts = (
        (1, 18),
        (2, 19),
        (3, 23),
        (4, 21),
        (5, 20),
        (6, 22),
        (7, 17))

minClassNo = 0; maxClassNo =0
minCnt = 0; maxCnt =0

for classNo, cnt in studentCnts:
    if minCnt == 0 or minCnt > cnt:
        minClassNo = classNo
        minCnt = cnt

    if maxCnt < cnt:
        maxClassNo = classNo
        maxCnt = cnt

print('학생 수가 가장 적은 학급(학생수) : {}학급({})명'.format(minClassNo, minCnt))
print('학생 수가 가장 많은 학급(학생수) : {}학급({})명'.format(maxClassNo, maxCnt))
