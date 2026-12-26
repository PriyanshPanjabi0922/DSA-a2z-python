nums = [0,1,4,7,9,12,20]
target = 13

def solution(nums,target):
    n = len(nums)
    low = 0
    high = n-1


    while low <= high:
        mid = (low + high) // 2

        if nums[mid] == target:
            return mid

        elif nums[mid] > target:
            high = mid -1

        else:
            low = mid + 1

    return -1

answer  = solution(nums,target)
print(answer)
