students = (1, 19), (2, 20), (3, 22), (4, 18), (5, 21), (6, 22), (7,  17)

sum = 0
avg = 0

for classNo, cnt in students:
    print('{}학급 학생수 : {}명'.format(classNo, cnt))
    sum += cnt

avg = sum / len(students)
print('전체 학생 수 %.f명' % sum)
print('평균 학생 수 %.f명' % avg)

