nums = [1,3,5,7,12]
target = 0

def Solution(nums,target):
    n = len(nums)
    low = 0
    high = n-1
    my_final_result = n

    while low <= high:
        mid = (low + high) // 2

        if nums[mid] == target:
            return mid

        elif nums[mid] > target:
            my_final_result = mid
            high = mid - 1

        else:
            low = mid + 1

    return my_final_result

answer = Solution(nums,target)
print(answer)