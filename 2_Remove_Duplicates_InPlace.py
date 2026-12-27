#remove duplicates from sorted array inplace
def remove_duplicates(nums):
    if not nums:
        return 0
    x = 1
    for i in range(1, len(nums)):
        if nums[i] != nums[i - 1]:
            nums[x] = nums[i]
            x += 1
    return x

nums = [0,0,1,1,1,2,2,3,3,4]
k = remove_duplicates(nums)
print(k, nums[:k])  # 5 [0, 1, 2, 3, 4]