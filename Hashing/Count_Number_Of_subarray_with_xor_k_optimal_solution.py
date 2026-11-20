nums = [4,2,2,6,4]
k = 6

def solution(nums,k):
    n = len(nums)
    cnt = 0
    prefix_dict = {0:1}
    xor = 0


    for i in range(n):
        xor ^= nums[i]

        x = xor ^ k

        if x in prefix_dict:
            cnt+=prefix_dict[x]

        if xor in prefix_dict:
            prefix_dict[xor] +=1
        else:
            prefix_dict[xor] = 1

    return cnt

answer = solution(nums,k)
print(answer)
