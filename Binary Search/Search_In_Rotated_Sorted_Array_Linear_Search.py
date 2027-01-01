nums = [1]
target = 0

def search_in_rotated_sorted_array(nums,target):
    n = len(nums)

    for i in range(n):
        if nums[i] == target:
            return i
    return -1

result = search_in_rotated_sorted_array(nums,target)
print(result)
