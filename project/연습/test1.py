nums = [4, 7, 10, 2, 4, 7, 0, 2, 7, 3, 9]
print(f'nums: {nums}')
print(f'len(nums): {len(nums)}')

searchNums = int(input('숫자 입력 : '))
searchResultIdx = []

nums.append(searchNums)

n= 0
while True:
    if nums[n] == searchNums:
        if n != len(nums)-1:
            searchResultIdx.append(n)
        else:
            break
    n += 1
    return searchResultIdx

print(f'searchResultIdx: {searchResultIdx}')


