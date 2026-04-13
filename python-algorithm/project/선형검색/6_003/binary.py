datas = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
print(f'datas = {datas}')
print(f'datas length = {len(datas)}')

searchData = int(input('search Data : '))
searchResultIdx = -1

startIdx = 0
endIdx = len(datas) - 1
midIdx = (startIdx + endIdx) // 2
midVal = datas[midIdx]

print(f'midIdx = {midIdx}')
print(f'midVal = {midVal}')

while searchData <= datas[len(datas)-1] and searchData >= datas[0]:

    if searchData == datas[len(datas)-1]:
        searchResultIdx = len(datas) - 1
        break

    if searchData > midVal:
        starIdx = midIdx
        midIdx = (starIdx + endIdx) // 2
        midVal = datas[midIdx]
        print(f'midIdx = {midIdx}')
        print(f'midVal = {midVal}')

    elif searchData < midVal:
        endIdx = midIdx
        midIdx = (startIdx + endIdx) // 2
        midVal = datas[midIdx]
        print(f'midIdx = {midIdx}')
        print(f'midVal = {midVal}')

    elif searchData == midVal:
        searchResultIdx = midIdx
        break

print(f'searchResultIdx = {searchResultIdx}')