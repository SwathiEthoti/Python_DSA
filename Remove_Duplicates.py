#remove duplicates from list with and without using set
def unique_nums(nums:list):
    unique=[]
    for num in nums:
        if num not in unique:
            unique.append(num)
    return unique
nums=[1,2,2,3,1,4,5,6]
print(unique_nums(nums))


# by using sets 
nums=[1,2,2,3,1,4,5,6]
print(list(set(nums)))