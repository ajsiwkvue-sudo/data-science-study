import binaryMode

if __name__ == '__main__':

    nums = [1, 2, 4, 6, 7, 8, 10, 11, 13, 15, 16, 17, 20, 21, 23, 24, 27, 28]
    searchNum = int(input('input Number : '))

    resultIdx = binaryMode.searchNumberByBinaryAlogorithm(nums, searchNum)
    print(f'nums : {nums}')

    if resultIdx == -1:
        print('No results found.')
        print(f'resultIdx : {resultIdx}')
    else:
        print('>>> Search Results <<<')
        print(f'>>> search result index : {resultIdx}')
        print(f'>>> search result index : {nums[resultIdx]}')
