from abc import ABCMeta, abstractmethod

class Calculator(metaclass=ABCMeta):

    @abstractmethod
    def add(self, a, b):
        pass

    @abstractmethod
    def sub(self, a, b):
        pass

    @abstractmethod
    def mul(self, a, b):
        pass

    @abstractmethod
    def div(self, a, b):
        pass

class DeveloperCalculator(Calculator):

    def add(self, a, b):
        return a + b

    def sub(self, a, b):
        return a - b

    def mul(self, a, b):
        return a * b

    def div(self, a, b):
        return a / b

    def mod(self, a, b):
        return a % b

    def flo(self, a, b):
        return a // b

cal = DeveloperCalculator()
print(cal.add(10, 20))
print(cal.sub(10, 20))
print(cal.mul(10, 20))
print(cal.div(10, 20))
print(cal.mod(10, 20))
print(cal.flo(10, 20))

