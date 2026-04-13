class CalculatorSuper:

    def add(self, a, b):
        return a + b

    def sub(self, a, b):
        return a - b

class CalculatorChild(CalculatorSuper):

    def mul(self, a, b):
        return a * b

    def div(self, a, b):
        return a / b

cal = CalculatorChild()

# print(f'cal.add(10, 20) = {cal.add(10, 20)}')
# print(f'cal.sub(10, 20) = {cal.sub(10, 20)}')
# print(f'cal.mul(10, 20) = {cal.mul(10, 20)}')
# print(f'cal.div(10, 20) = {cal.div(10, 20)}')
