nums = [3,8,8,8,11,12]
target =20

def first_last_occurrence(nums,target):
    n = len(nums)

    first = -1
    last = -1

    for i in range(n):
        if nums[i] == target:
            # update when first found it .
            if first == -1:
                first = i

            # Everytime update when get the target so that at last we get the last 
            # Postion 
            last = i

    return [first,last]

answer = first_last_occurrence(nums,target)
print(answer)

