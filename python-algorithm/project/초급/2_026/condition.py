print('1.카페라떼(3.5) \t 2.에스프레소(3.0) \t 3.아메리카노(2.0) \t 4.곡물라떼(4.0) \t 5.밀크티(4.3)')
userSelectNumber = int(input('메뉴 선택 : '))
print('-' * 20)
if userSelectNumber == 1:
    print('메뉴 : {} \n가격 : {}원'.format('카페라떼','3,500'))
elif userSelectNumber == 2:
    print('메뉴 : {} \n가격 : {}원'.format('에스프레소','3,000'))
elif userSelectNumber == 3:
    print('메뉴 : {} \n가격 : {}원'.format('아메리카노','2,000'))
elif userSelectNumber == 4:
    print('메뉴 : {} \n가격 : {}원'.format('곡물라떼','4,000'))
else:
    print('메뉴 : {} \n가격 : {}원'.format('밀크티','4,300'))