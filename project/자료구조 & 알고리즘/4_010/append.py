# students = ['홍길동', '박찬호', '이용규','박승철', '김지은']
# print('students : {}'.format(students))
# print('students length : {}'.format(len(students)))
# print('last index : {}'.format(len(students) - 1))
#
# students.append('강호동')
# print('students : {}'.format(students))
# print('students length : {}'.format(len(students)))
# print('last index : {}'.format(len(students) - 1))


# scores = [['국어', 88],
#           ['영어', 91]]
#
# print('scores : {}'.format(scores))
# print('scores length : {}'.format(len(scores)))
# print('last index : {}'.format(len(scores) - 1))
#
# scores.append(['수학', 96])
# print('scores : {}'.format(scores))
# print('scores length : {}'.format(len(scores)))
# print('last index : {}'.format(len(scores) - 1))
#
# for subject, score in scores:
#     print('과목 : {}, 점수 : {}'.format(subject, score))


myFamilyAge = [['아빠', 40], ['엄마', 48], ['나', 9]]
print(myFamilyAge)

myFamilyAge.append(['동생', 1])
print(myFamilyAge)

for name, age in myFamilyAge:
    print('name : {}, age : {}'.format(name, age))