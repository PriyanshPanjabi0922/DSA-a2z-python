nums = [1]
target = 0

def search_in_rotated_sorted_array(nums,target):
    n = len(nums)
    low = 0
    high = n-1

    while low<= high:
        mid = (low + high) // 2

        # If we get the target then return
        if nums[mid] == target:
            return mid

        #left side is sorted

        elif nums[low] <= nums[mid]:
            # check if target is in the left sorted half 
            if nums[low] <= target < nums[mid]:
                high = mid - 1

            else:
                low = mid + 1

        #right side is sorted 

        else:
            # check if target is in the right sorted half
            if nums[mid] < target <= nums[high]:
                low = mid + 1
            else:
                high = mid - 1

    #  if target is not in nums 

    return -1

result= search_in_rotated_sorted_array(nums,target)
print(result)
