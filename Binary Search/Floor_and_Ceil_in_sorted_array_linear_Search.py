nums = [3,4,4,7,8,10]
x = 15

def solution(nums,x):
    n = len(nums)
    val_floor = -1
    val_ceil = -1

    for i in range(n):

        # if it the val is x then return it that's it
        if nums[i] == x:
            val_ceil = val_floor = nums[i]
            return val_floor,val_ceil
        
        elif nums[i] > x:
            val_ceil = nums[i]
            break

        else:
            val_floor = nums[i]

    return val_floor,val_ceil

answer  = solution(nums,x)
print(answer)