# class Car :
#     def __init__(self, col, len):
#         self.color = col
#         self.length = len
#
#     def doStop(self):
#         print('STOP!!')
#
#     def doStart(self):
#         print('START!!')
#
#     def printCarInfo(self):
#         print(f'self.color : {self.color}')
#         print(f'self.length : {self.length}')
#
#
# car1 = Car('red', 200)
# car2 = Car('blue', 300)
#
# car1.printCarInfo()
# car2.printCarInfo()

class airplane :
    def __init__(self, color, length, weight):
        self.color = color
        self.length = length
        self.weight = weight

    def doStart(self):
        print('출발!!')

    def doEnd(self):
        print('도착!!')

    def printAirplenInfo(self):
        print(f'self.color : {self.color}')
        print(f'self.length : {self.length}')
        print(f'self.weight : {self.weight}')

airplane1 = airplane('Red', 8, 1500)
airplane2 = airplane('Red', 9, 1700)

airplane1.doStart()
airplane2.doStart()
airplane1.printAirplenInfo()
airplane2.printAirplenInfo()