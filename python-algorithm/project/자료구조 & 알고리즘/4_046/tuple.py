# numbers = 8.7, 9.0, 9.1, 9.2, 8.6, 9.3, 7.9, 8.1, 8.3
# print(f'numbers : {numbers[:4]}')
# print(f'numbers : {numbers[2:5]}')
# print(f'numbers : {numbers[3:]}')
# print(f'numbers : {numbers[2:-1]}')
# print(f'numbers : {numbers[::3]}')
# print(f'최솟값 : {min(numbers)}')
# print(f'최솟값 : {numbers.index(min(numbers))}')
# print(f'최댓값 : {max(numbers)}')
# print(f'최댓값 : {numbers.index(max(numbers))}')

korScore = int(input('국어 점수 입력 : '))
engScore = int(input('영어 점수 입력 : '))
matScore = int(input('수학 점수 입력 : '))
sciScore = int(input('과학 점수 입력 : '))
hisScore = int(input('국사 점수 입력 : '))

scores = ({'kor' : korScore},
          {'eng' : engScore},
          {'mat' : matScore},
          {'sci' : sciScore},
          {'his' : hisScore})

for item in scores:
    for key in item.keys():
        if item[key] >= 90:
            item[key] = 'A'
        elif item[key] >= 80:
            item[key] = 'B'
        elif item[key] >= 70:
            item[key] = 'C'
        elif item[key] >= 60:
            item[key] = 'D'
        else:
            item[key] = 'E'

print(scores)