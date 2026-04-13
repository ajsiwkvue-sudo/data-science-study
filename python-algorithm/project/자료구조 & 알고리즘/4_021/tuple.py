students = ('홍길동', '박찬호', '이용규', '박승철', '김지은')
print(students[2])

for student in range(5):
    if student % 2 == 0:
        print('인덱스 짝수 : students[{}] : {}'.format(student, students[student]))
    else:
        print('인덱스 홀수 : students[{}] : {}'.format(student, students[student]))