tempNums = [4, 7, 10, 2, 4, 7, 0, 2, 7, 3, 9]

print(f'nums = {tempNums}')
print(f'nums length = {len(tempNums)}')



def searchNums(tempNums):
    searchData = int(input('input search number : '))
    searchResultIdx = []

    tempNums.append(searchData)

    n = 0
    while True:
        if tempNums[n] == searchData:
            if n != len(tempNums) - 1:
                searchResultIdx.append(n)
            else:
                break
        n += 1
    return searchResultIdx
result = searchNums(tempNums)

print(f'nums = {tempNums}')
print(f'nums length = {len(tempNums)}')
print(f'searchResultIdx = {result}')
print(f'searchResultCnts = {len(result)}')