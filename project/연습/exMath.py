#거리(km) = 시간(h) * 속도(km/h)

def getDistance(speed, hour, minute):
    distance = speed * (hour + minute / 60)
    return distance

def getTime(speed, distance):
    time = distance / speed
    h = int(time)
    m = int((time - h) * 60)

    return [h, m]


# s = int(input('속도(km/h) 입력 : '))
# h = int(input('시간(h) 입력 : '))
# m = int(input('시간(m) 입력 : '))
# print(f'{s}(km/h)속도로 {h}(h)시간 {m}(m)분 동안 달린 거리 : {getDistance(s, h, m)}(km)')

d = float(input('거리(km) 입력 : '))
s = int(input('속도(km/h) 입력 : '))
t = getTime(s, d)
print(f'{d}(km)거리를 {s}(km/h)속도로 달린 시간 : {t[0]}(h)시간 {t[1]}(m)분')
