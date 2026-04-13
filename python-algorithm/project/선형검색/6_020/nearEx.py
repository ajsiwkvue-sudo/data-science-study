import near

scores = []

kor = int(input('korScore : '))
scores.append(kor)

eng = int(input('engScore : '))
scores.append(eng)

mat = int(input('matScore : '))
scores.append(mat)

sci = int(input('sciScore : '))
scores.append(sci)

his = int(input('hisScore : '))
scores.append(his)

totalScore = sum(scores)
print(f'totalScore : {totalScore}')
avgScore = totalScore / len(scores)
print(f'avgScore : {avgScore}')

grade = near.getNearNum(avgScore)
print(f'grade : {grade}')