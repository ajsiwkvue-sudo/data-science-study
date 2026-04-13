playerScore = (9.5, 8.9, 9.2, 9.8, 8.8, 9.0)
print('playerScore: {}'.format(playerScore))

playerScore = list(playerScore)
playerScore.sort()
print('playerScore: {}'.format(playerScore))

playerScore.pop(0)
playerScore.pop(len(playerScore)-1)

playerScore = tuple(playerScore)
print('playerScore: {}'.format(playerScore))