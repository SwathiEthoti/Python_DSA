def duplicate_ele(nums):
    dup_ele=[]
    uniq=[]
    for num in nums:
        if num not in uniq:
            uniq.append(num)
        else:
            dup_ele.append(num)
    return dup_ele
nums=[1,2,3,1,4,2,3]
print(duplicate_ele(nums))

"""
Function	         Time Complexity	Space Complexity	Why
duplicate_ele (List approach)	O(n²)	O(n)	The for loop runs n times, and inside every iteration, 
                                                if num in uniq: performs a linear search (O(n)) across the uniq list. 
                                                n × n = O(n²).
dup_nums_list (Set approach)	O(n)	O(n)	The for loop runs n times, and if num in seen: uses a hash table lookup 
                                                 (O(1) average time). n × 1 = O(n).
"""

def dup_nums_list(nums):
    seen=set()
    dup=set()
    for num in nums:
        if num in seen:
            dup.add(num)
        else:
            seen.add(num)
    return list(dup)
nums=[1,2,10,90,2,90,10]
print(dup_nums_list(nums))