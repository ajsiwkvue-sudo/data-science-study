# studentCnts = [[1, 19], [2, 20], [3, 22], [4, 18], [5, 21]]
# for classNo, cnt in studentCnts:
#     print('{}학급 학생 수 : {}'.format(classNo, cnt))

studentCnts = [[1, 19], [2, 20], [3, 22], [4, 18], [5, 21]]
sum = 0

for classNo, cnt in studentCnts:
    print('{}학급 학생수 : {}'.format(classNo, cnt))
    sum += cnt

avg = sum / len(studentCnts)

print('전체 학생 수 : {}명'.format(sum))
print('평균 학생 수 : {}명'.format(avg))