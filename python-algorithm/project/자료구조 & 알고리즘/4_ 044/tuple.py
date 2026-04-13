scores = (3.7, 4.2), (2.9, 4.3), (4.1, 4.2)
total = 0

for s1 in scores:
    for s2 in s1:
        total += s2

avg = total / 6
print(f'3학년 총학점 : {round(total, 1)}')
print(f'3학년 평균 : {round(avg, 1)}')

grade4TargetScore = round(4.0 * 8 - total, 1)
print(f'4학년 목표 총학점 : {grade4TargetScore}')

minScore = round(grade4TargetScore / 2, 1)
print(f'4학년 한학기 최소학점 : {minScore}')

scores = list(scores)
scores.append((minScore, minScore))

scores = tuple(scores)
print(f'scores : {scores}')
