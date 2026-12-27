nums = [3,5,8,15,19]
x = 25

def solution(nums,x):
    n = len(nums)

    for i in range(n):
        if nums[i] >= x:
            return i

    return n

Ans = solution(nums,x)
print(Ans)