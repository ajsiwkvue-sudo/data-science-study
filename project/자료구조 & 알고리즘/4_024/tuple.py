myFavoriteNumber = (1, 3, 5, 6, 7)
friendFavoriteNumber = (2, 3, 5, 8, 10)

print('myFavoriteNumber: {}'.format(myFavoriteNumber))
print('friendFavoriteNumber: {}'.format(friendFavoriteNumber))

for number in friendFavoriteNumber:
    if number not in myFavoriteNumber:
        myFavoriteNumber += (number, )

print('myFavoriteNumber: {}'.format(myFavoriteNumber))
