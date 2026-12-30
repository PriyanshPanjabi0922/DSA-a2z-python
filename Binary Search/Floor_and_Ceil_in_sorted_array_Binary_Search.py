nums = [3,4,4,7,8,10]
x = 15

def solution(nums,x):
    n = len(nums)
    low = 0
    high = n-1
    val_floor = -1
    val_ceil = -1

    while low<= high:
        mid = (low + high) // 2

        if nums[mid] == x:
            val_floor = val_ceil = nums[mid]
            return val_floor,val_ceil

        elif nums[mid] > x:
            val_ceil = nums[mid]
            high = mid -1

        else:
            val_floor = nums[mid]
            low = mid+1 

    return val_floor,val_ceil

answer =solution(nums,x)
print(answer)