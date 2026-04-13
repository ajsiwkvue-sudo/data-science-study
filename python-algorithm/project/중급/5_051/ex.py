import utilitybill as ub

inputIncome = int(input('수입 입력 : '))
ub.setIncome(inputIncome)

waterIncome = int(input('수도요금 입력 : '))
ub.setWaterPrice(waterIncome)

electricIncome = int(input('전기요금 입력 : '))
ub.setElectricPrice(electricIncome)

gasIncome = int(input('가스요금 입력 : '))
ub.setGasPrice(gasIncome)

print(f'공과금 : {ub.getUtilityBill()}')
print(f'수입대비 공과금 비율 : {ub.getUtilityBillRate()}%')


