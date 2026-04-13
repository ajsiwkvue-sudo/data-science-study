hightTemperature = 28
lowTemperature = 20

innerTemperature = int(input('실내 온도 : '))

if innerTemperature >= hightTemperature :
    print('냉방 작동!')

if innerTemperature <= lowTemperature :
    print('난방 작동!')
