import mod

scores = [100, 64, 94, 66, 75, 58, 99, 76, 96, 74,
          54, 73, 88, 70, 68, 50, 95, 89, 69, 98]


scoresAvg = mod.getAvg(scores)
scoresMax = mod.getMax(scores)
deviation = mod.getDeviation(scoresAvg, scoresMax)

print(f'scoresAvg: {scoresAvg}')
print(f'scoresMax: {scoresMax}')
print(f'deviation: {deviation}')