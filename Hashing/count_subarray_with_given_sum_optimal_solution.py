nums = [1,2,3,-3,1,1,1,4,2,-3]
k = 3

def solution(nums,k):
    n = len(nums)

    prefix_count = {0:1}
    prefix_sum = 0
    cnt = 0

    for i in range(n):
        prefix_sum += nums[i]
        needed_sum = prefix_sum - k

        cnt += prefix_count.get(needed_sum,0) 

        prefix_count[prefix_sum] = (
            prefix_count.get(prefix_sum,0) + 1
        )

    return cnt

answer = solution(nums,k)
print(answer)