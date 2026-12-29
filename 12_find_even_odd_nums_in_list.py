def even_odd_nums(nums):
    even=[]
    odd=[]
    for num in nums:
        if num%2==0:
            even.append(num)
        else:
            odd.append(num)
    print(even)
    print(odd)
nums=[10,11,12,13,14,15]
even_odd_nums(nums)
