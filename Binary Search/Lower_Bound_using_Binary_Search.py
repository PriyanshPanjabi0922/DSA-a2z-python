nums = [3,5,8,15,19]
x = 25

def solution(nums,x):
    n = len(nums)
    low = 0 #index
    high = n-1 #index
    answer = n 

    while low <= high:
        mid = (low + high) // 2

        ## it can be or not , only two possibility

        # if true
        if nums[mid] >= x:
            answer = mid
            high = mid - 1

        # if not

        else:
            low = mid + 1

    return answer

Ans = solution(nums,x)
print(Ans)

        
    
