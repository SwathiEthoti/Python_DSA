def largest_num(nums):
    large=nums[0]
    for num in nums:
        if num>large:
            large=num
    return large
nums=[2,3,4,23,55,56,23]
print(largest_num(nums))