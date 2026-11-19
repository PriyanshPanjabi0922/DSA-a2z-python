nums = [1,2,3,1,1,1,1,4,2,3]
k = 3

def solution(nums,k):
    n =len(nums)
    maxLen = 0

    for i in range(n):
        prefix_sum = 0

        for j in range(i,n):
            prefix_sum += nums[j]

            if prefix_sum == k :
                maxLen = max(maxLen,j-i+1)

    return maxLen

answer = solution(nums,k)
print(answer)
