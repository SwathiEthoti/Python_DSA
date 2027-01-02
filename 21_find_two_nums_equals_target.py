def two_nums_sum(nums:list,target:int):
    seen={}
    for indx,value in enumerate(nums):
        needed=target-value
        if needed in seen:
            print("Found target nums: ",seen[needed],indx)
        else:
            seen[value]=indx

nums=[1,2,3,4,2,1]
two_nums_sum(nums,5)