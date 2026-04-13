students = {'S21-0001':
                {'이름' : '최성훈',
                 '성구분' : 'M',
                 '전공' : '디자인',
                 '연락처' : '010-1234-5678',
                 '메일': 'hum@gmail.com',
                 '취미' : ['농구', '음악']},
            'S21-0002':
                {'이름': '탁영우',
                 '성구분': 'M',
                 '전공': '바리스타',
                 '연락처': '010-1234-5678',
                 '메일': 'yeong@gmail.com',
                 '취미': '축구'},

            'S21-0003':
                {'이름': '황진영',
                 '성구분': 'F',
                 '전공': '음악',
                 '연락처': '010-1234-5678',
                 '메일': 'hwang@gmail.com',
                 '취미': ['수영', '코딩']}

            }

for key1 in students.keys():
    print(f'학생번호 : {key1}')

    student = students[key1]
    for key2 in student.keys():
        print('{} : {}'.format(key2, student[key2]))

studentNo = input('학생 번호 입력 : ')
print('{} : {}'.format(studentNo, student[studentNo]))
print('{} : {}'.format(studentNo, student[studentNo]))