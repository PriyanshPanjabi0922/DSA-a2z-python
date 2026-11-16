nums = [1,2,3,-3,1,1,1,4,2,-3]
k =3

def solution(nums,k):
    n = len(nums)
    cnt= 0

    for i in range(n):
        sum = 0 
        for j in range(i,n):
            sum += nums[j]
            
            if sum == k:
                cnt+=1

    return cnt

answer = solution(nums,k)
print(answer)