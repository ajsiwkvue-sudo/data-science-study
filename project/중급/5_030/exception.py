evenList = []; oddList = []; floatList =[]

n = 1
while n < 6 :
    try:
        num = float(input('input number : '))
    except:
        print('에러가 발생했습니다')
        print('input number again')
        continue
    else:
        if num - int(num) != 0 :
            print('float number!')
            floatList.append(num)
        else:
            if num % 2 == 0:
                print('even number!')
                evenList.append(int(num))
            else:
                print('odd number!')
                oddList.append(int(num))
    n += 1

print(f'evenList: {evenList}')
print(f'oddList: {oddList}')
print(f'floatList: {floatList}')
