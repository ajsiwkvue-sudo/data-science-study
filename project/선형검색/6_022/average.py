import near

scores = [8.9, 7.6, 8.2, 9.1, 8.8, 8.1, 7.9, 9.4, 7.2, 8.7]
top5PlayerScores = [9.12, 8.95, 8.12, 7.9, 7.88]
print(f'top5PlayerScores : {top5PlayerScores}')

total = 0; average = 0
for n in scores:
    total += n

average = round(total / len(scores), 2)
print(f'average : {average}')

tp = near.Top5Players(top5PlayerScores, average)
tp.setAlignScore()
top5PlyerScores = tp.getFinalTop5Scores()
print(f'top5PlyerScores : {top5PlyerScores}')
