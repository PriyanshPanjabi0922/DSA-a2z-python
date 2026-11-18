nums = [1,2,3,1,1,1,1,4,2,3]
k = 3

def solution(nums,k):
    n = len(nums)
    maxLen = 0
    sum = 0

    prefix_Sum_Dict = {}

    for i in range(n):
        sum+= nums[i]
        if sum ==k:
            maxLen = max(maxLen,i+1)

        rem = sum - k

        if rem in  prefix_Sum_Dict:
            length = i - prefix_Sum_Dict[rem]
            maxLen = max(maxLen,length)

        if sum not in prefix_Sum_Dict:
            prefix_Sum_Dict[sum] = i

    return maxLen

answer = solution(nums,k)
print(answer)