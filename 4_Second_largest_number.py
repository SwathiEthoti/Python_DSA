#second largest number in the list
def sec_largest(nums):
    first=second=float("-inf")
    for num in nums:
        if num>first:
            second=first
            first=num
        elif first>num>second:
            second=num
    return second
nums=[20,30,22,44,12,56]
print(sec_largest(nums))