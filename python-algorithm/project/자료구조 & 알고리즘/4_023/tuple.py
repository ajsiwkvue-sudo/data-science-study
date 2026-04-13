students = ('홍길동', '박찬호', '이용규', '박승철', '김지은')
# sLength = len(students)
# print(sLength)
#
# for i in range(len(students)):
#     print('i : {}'.format(i))
#     print('students[{}] : {}'.format(i, students[i]))

n = 0
while n < len(students):
    print('n : {}'.format(n))
    print('students[{}] : {}'.format(n, students[n]))
    n += 1

for student in students:
    print('student : {}'.format(student))

myFavoriteSports = ('수영', '배구', '야구', '조깅')

for i in range(len(myFavoriteSports)):
    print('myFavoriteSports[{}]: {}'.format(i, myFavoriteSports[i]))

