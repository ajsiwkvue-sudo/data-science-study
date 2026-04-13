# 문제 2. 평균/최댓값/최솟값 계산기
#
# 정수 리스트를 입력받아 평균, 최댓값, 최솟값을 각각 구해 리턴하는 함수 작성
# (average.py, maxModule.py, min.py 관련 복습)
#
# 🔸출력 예시
# 입력: [3, 5, 10, 7]
# 평균: 6.25
# 최댓값: 10
# 최솟값: 3


def cal(nums):
    maxNum = nums[0]
    minNum = nums[0]
    total = 0

    for i in nums:
        total += i
        if i > maxNum:
            maxNum = i
        if i < minNum:
            minNum = i
    avg = total / len(nums)
    return maxNum, minNum, avg

inputN = list(map(int, input('정수 : ').split()))
result = cal(inputN)
print(f'평균 : {result[2]}')
print(f'최댓값 : {result[0]}')
print(f'최솟값 : {result[1]}')
