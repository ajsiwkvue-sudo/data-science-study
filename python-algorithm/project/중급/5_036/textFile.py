# uri ='/Users/yunani/Desktop/'
# w 모드
# file = open('/Users/yunani/Desktop/hello.txt','w')
# file.write('Hello World')
# file.close()

# # a 모드
# file = open('/Users/yunani/Desktop/hello.txt','a')
# file.write('\nNice to meet you')
# file.close()

# x 모드
# file = open('/Users/yunani/Desktop/hello.txt','x')
# file.write('\nNice to meet you')
# file.close()

# r 모드
# file = open('/Users/yunani/Desktop/hello.txt','r')
# str = file.read()
# print(f'str : {str}')
# file.close()

uri = '/Users/yunani/Desktop/'

def writePrimeNumber(n):
    file = open(uri + 'prime_numbers.txt', 'a')
    file.write(str(n))
    file.write('\n')
    file.close()

inputNumber = int(input('0보다 큰 정수 입력 : '))
for number in range(2, inputNumber + 1):
    flag = True
    for n in range(2, number):
        if number % n == 0:
            flag = False
            break

    if flag:
        writePrimeNumber(number)


