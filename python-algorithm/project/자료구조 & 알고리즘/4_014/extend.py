# list1 = ['홍길동', '박찬호', '이용규']
# list2 = ['강호동', '박승철', '김지은']

# list1.extend(list2)
# print(list1)

# list3 = list1 + list2
# print(list3)

myFavoriteNumber = [1, 3, 5, 6, 7]
friendFavoriteNumber = [2, 3, 5, 8, 10]

addList = myFavoriteNumber + friendFavoriteNumber
print('addList : {}'.format(addList))

result = []
for number in addList:
    if number not in result:
        result.append(number)
print('result : {}'.format(result))