nums = [1,3,5,7,12]
target = 0

def solution(nums,target):
    n = len(nums)

    for i in range(n):
        if nums[i] >= target:
            return i
    return n

answer = solution(nums,target)
print(answer)