import random

rNum = random.sample(range(1, 101), 10)
evens = []
odds = []

for n in rNum:
    if n % 2 == 0:
        evens.append(n)
    else:
        odds.append(n)

print(f'짝수 : {evens}, 개수 : {len(evens)}')
print(f'홀수 : {odds}, 개수 : {len(odds)}')