nums = [7,8,1,2,3,3,3,4,5,6]
k = 2

def search_in_rotated_sorted_array_II(nums,k):
    n = len(nums)

    for i in range(n):
        if nums[i] == k:
            return True

    return False 

result = search_in_rotated_sorted_array_II(nums,k)
print(result)
