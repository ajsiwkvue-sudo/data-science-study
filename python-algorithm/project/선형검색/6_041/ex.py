import nearMod

uWeight = float(input('input weight(kg) : '))
uHeight = float(input('input height(m) : '))

na = nearMod.BmiAlgorithm(uWeight, uHeight)
na.calculatorBMI()
na.printUserCondition()