def printArea():
    triangle = width * height / 2
    square = width * height

    print('삼각형 넓이:',triangle)
    print('사각형 넓이:',square)

width = int(input('가로 길이 입력 : '))
height = int(input('세로 길이 입력 : '))

printArea()