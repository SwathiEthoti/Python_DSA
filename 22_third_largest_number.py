def third_larger_num(nums):
    first=second=third=float("-inf")

    for num in nums:
        if num in (first,second,third):
            continue
        if num>first:
            third=second
            second=first
            first=num
        elif num>second:
            third=second
            second=num
        elif num > third:
            third = num
            
    # Fallback to max if fewer than 3 distinct numbers exist 
    return third if third != float("-inf") else first

nums=[10,11,12,14]
print(third_larger_num(nums))