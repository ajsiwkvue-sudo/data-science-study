# friends = []
#
# for i in range(5):
#     friends.append(input('친구 이름 입력 : '))
#
# print(f'friends\t : {friends}')
#
# friends.sort()
# print(f'friends\t : {friends}')
# friends.sort(reverse=True)
# print(f'friends\t : {friends}')

numbers = [2, 22, 7, 8, 9, 2, 7, 3, 5, 2, 7, 1, 3]
print(f'numbers : {numbers}')

idx = 0
while True:
    if idx >= len(numbers):
        break

    if numbers.count(numbers[idx]) >= 2:
        numbers.remove(numbers[idx])
        continue
    idx += 1

print(f'numbers : {numbers}')