nums = [1,2,3,1,1,1,1,4,2,3]
k = 3

def solution(nums,k):
    n = len(nums)
    maxLen = 0

    for i in range(n):
        
        for j in range(i,n):
            sum = 0

            for idx in range(i,j+1):
                sum += nums[idx]
            if sum == k :
                maxLen = max(maxLen,j-i+1)

    return maxLen

answer = solution(nums,k)
print(answer)

## Brutal force best i can do :

def solution2(nums,k):
    n =len(nums)
    maxLen = 0

    for i in range(n):
        sum = 0

        for j in range(i,n):
            sum += nums[j]

            if sum == k :
                maxLen = max(maxLen,j-i+1)

    return maxLen

answer2 = solution2(nums,k)
print(answer2)
