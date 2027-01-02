nums = [7,8,1,2,3,3,3,4,5,6]
k = 2

def search_in_rotated_sorted_array_II(nums,k):
    n = len(nums)
    low = 0
    high = n-1

    while low <= high:
        mid = (low + high)// 2

        # if k is in nums
        if nums[mid] == k:
            return True

        # if low , high and mid are duplicate then ,
        if nums[low] == nums[mid] == nums[high]:
            low += 1
            high -= 1
            continue

        #left part is sorted
        elif nums[low] <= nums[mid]:
            #  if k is present in the range 
            if nums[low] <= k < nums[mid]:
                high = mid - 1
            else:
                low = mid + 1

        #right side is sorted 
        else:
            #  if k is present in the range
            if nums[mid] < k <= nums[high]:
                low = mid + 1
            else:
                high = mid - 1

    return False

result = search_in_rotated_sorted_array_II(nums,k)
print(result)
