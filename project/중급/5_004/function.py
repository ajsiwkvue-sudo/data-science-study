def printScore(kor, eng, mat):
    sum = kor + eng + mat
    avg = sum / 3

    print('총점 : {}'.format(sum))
    print('평균 : {}'.format(round(avg,2)))

kor = int(input('국어 점수 입력 : '))
eng = int(input('영어 점수 입력 : '))
mat = int(input('수학 점수 입력 : '))

printScore(kor, eng, mat)