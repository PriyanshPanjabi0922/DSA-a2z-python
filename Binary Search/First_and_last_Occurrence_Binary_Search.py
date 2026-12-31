nums = [3,8,8,8,11,12]
target =20

def lower_bound(nums,x):
    n = len(nums)
    low = 0 #index
    high = n-1 #index
    lb = n 

    while low <= high:
        mid = (low + high) // 2

        ## it can be or not , only two possibility

        # if true
        if nums[mid] >= x:
            lb = mid
            high = mid - 1

        # if not

        else:
            low = mid + 1

    return lb

def upper_bound(nums,x):
    n = len(nums)
    low = 0 #index
    high = n-1 #index
    ub = n 

    while low <= high:
        mid = (low + high) // 2

        ## it can be or not , only two possibility

        # if true
        if nums[mid] > x:
            ub = mid
            high = mid - 1

        # if not

        else:
            low = mid + 1

    return ub

def first_and_last_occurrence(nums,target):
    n = len(nums)

    lb = lower_bound(nums,target)
    if lb == n or nums[lb] != target:
        return [-1,-1]

    ub = upper_bound(nums,target)

    return[lb,ub-1]

result = first_and_last_occurrence(nums,target)
print(result)

