nums = [4,2,2,6,4]
k = 6

def solution(nums,k):
    n = len(nums)
    cnt = 0

    for i in range(n):
        xor = 0
        for j in range(i,n):
            xor ^= nums[j]

            if xor == k:
                cnt+=1

    return cnt

answer = solution(nums,k)
print(answer)