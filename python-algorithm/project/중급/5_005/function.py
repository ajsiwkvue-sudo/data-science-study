def userNum(cm):
    result = cm * 10

    return result

length = float(input('길이(cm)입력 : '))
returnValue = userNum(length)
print('returnValue : {}mm'.format(returnValue))