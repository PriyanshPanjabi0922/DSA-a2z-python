nums = [1,2,3,1,1,1,1,4,2,3]
k = 3

def solution(nums,k):
    n =len(nums)
    maxLen = 0
    prefix_sum = 0
    prefix_dict = {}

    for i in range(n):
        prefix_sum += nums[i]

        if prefix_sum == k:
            maxLen = max(maxLen,i+1)

        rem = prefix_sum - k

        if rem in prefix_dict:
            length = i - prefix_dict[rem]
            maxLen = max(maxLen,length)

        if prefix_sum not in prefix_dict:
            prefix_dict[prefix_sum] = i

    return maxLen


answer = solution(nums,k)
print(answer)