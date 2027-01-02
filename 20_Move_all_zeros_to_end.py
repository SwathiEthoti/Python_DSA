def move_all_zeros(nums:list)->list:
    pos=0
    for i in range(len(nums)):
        if nums[i]!=0:
            nums[i],nums[pos]=nums[pos],nums[i]
            pos += 1
    return nums

nums=[1,0,2,3,0,4,5,0]
print(move_all_zeros(nums))
