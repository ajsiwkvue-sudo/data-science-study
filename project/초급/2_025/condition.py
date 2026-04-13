lowTemperature = int(input('최저 기온 : '))
highTemperature = int(input('최고 기온 : '))
dayTemperature = 11

if highTemperature - lowTemperature >= dayTemperature:
    print('일교차 : {}도'.format(highTemperature-lowTemperature))
    print('감기 조심하세요.')
else:
    print('일교차 : {}도'.format(highTemperature-lowTemperature))
    print('산책하기 좋은 날씨입니다.')

