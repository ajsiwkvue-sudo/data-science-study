import random
import bubble as b

students = []

for i in range(20):
    students.append(random.randint(170, 185))
print(f'students : {students}')

sortedStudents = b.bubbleSort(students, deepCopy = False)
print(f'students = {students}')
print(f'sorted students : {sortedStudents}')