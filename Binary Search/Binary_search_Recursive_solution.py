nums = [0,1,4,7,9,12,20]
target = 12
n = len(nums)
low = 0
high = n -1

def solution(nums,target,low,high):
    if low > high :
        return -1

    mid =  (low + high) // 2

    if nums[mid] == target:
        return mid
    elif nums[mid] > target:
        return solution(nums,target,low,mid-1)
    else:
        return solution(nums,target,mid+1,high)


answer = solution(nums,target,low,high)
print(answer)
