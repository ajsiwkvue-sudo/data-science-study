childPrice = 18000
infantPrice = 25000
adultPrice = 50000
specialDC = 50
def formattedNumber(n):
    return format(n, ',')

def printAirPlaneReceipt(c1, c2, i1, i2, a1, a2):

    cp = c1 * childPrice
    cp_dc = int(childPrice * 0.5 * c2)
    print(f'유아 {c1}명 요금 : {formattedNumber(cp)}원')
    print(f'유아 할인 대상 {c2}명 요금 : {formattedNumber(cp_dc)}원')
    ip = i1 * infantPrice
    ip_dc = int(infantPrice * 0.5 * i2)
    print(f'소아{i1}명 요금 : {formattedNumber(i1)}원')
    print(f'소아 할인 대상 {i2}명 요금 : {formattedNumber(ip_dc)}원')

    ap = a1 * adultPrice
    ap_dc = int(adultPrice * 0.5 * a2)
    print(f'성인{a1}명 요금 : {formattedNumber(ap)}원')
    print(f'유아 할인 대상 {a2}명 요금 : {formattedNumber(ap_dc)}원')

    print(f'Total : {c1 + c2 + i1 + i2 + a1 + a2}명')
    print(f'TotalPrice : {formattedNumber(cp + cp_dc + ip + ip_dc + ap + ap_dc)}원')

childCnt = int(input('유아 입력 : '))
speicalDCChildCnt = int(input('할인 대상 유아 입력 : '))
infantCnt = int(input('소아 입력 : '))
speicalDCInfantCnt = int(input('할인 대상 소아 입력 : '))
adultCnt = int(input('성인 입력 : '))
speicalDCAdultCnt = int(input('할인 대상 성인 입력 : '))

printAirPlaneReceipt(childCnt, speicalDCChildCnt, infantCnt, speicalDCInfantCnt, adultCnt, speicalDCAdultCnt)
print('-' * 60)
print('-' * 60)
