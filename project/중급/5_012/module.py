import addModule
import subModule
import divModule
import mulModule

def mod(n1, n2):
    return n1 % n2

if __name__ == '__main__':
    print(addModule.add(10, 20))
    print(subModule.sub(10, 20))
    print(mulModule.mul(10, 20))
    print(divModule.div(10, 20))