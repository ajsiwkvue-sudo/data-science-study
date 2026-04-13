def cmToMm(n):
    return round(n * 10, 3)

def mmToInch(n):
    return round(n * 0.393, 3)

def cmToM(n):
    return round(n * 0.01, 3)

def cmToFt(n):
    return round(n * 0.032, 3)

if __name__ == '__main__':
    print(f'10cm : {cmToMm(10)}mm')
    print(f'10cm : {mmToInch(10)}inch')
    print(f'10cm : {cmToM(10)}m')
    print(f'10cm : {cmToFt(10)}ft')