nums = [1,2,3]
k =3

def solution(nums,k):
    n = len(nums)
    cnt= 0

    for i in range(n):
        for j in range(i,n):
            sum = 0
            for idx in range(i,j+1):
                sum += nums[idx]

            if sum == k:
                cnt+=1

    return cnt

answer = solution(nums,k)
print(answer)