# students = ['홍길동', '박찬호', '이용규', '박승철', '김지은']
# print(students)
#
# students.insert(3, '강호동')
# print(students)
#
#
# words = ['I', 'a', 'boy.']
# for word in words:
#     print(word, end = '')
#
# words.insert(1, 'am')
# for word in words:
#     print(word, end = '')

numbers = [1, 3, 6, 11, 45, 54, 62, 74, 86]
inputNumber = int(input('숫자 입력 : '))

insertIdx = 0

for idx, number in enumerate(numbers):
    print(idx, number)

    if inputNumber < number and insertIdx == 0:
        insertIdx = idx

numbers.insert(insertIdx, inputNumber)
print('numbers : {}'.format(numbers))