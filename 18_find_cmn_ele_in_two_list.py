def cmn_elements(nums1,nums2):
    nums=[]
    for num in nums1:
        if num in nums2 and num not in nums:
            nums.append(num)
    return nums

nums1=[1,2,3,4,5]
nums2=[1,3,4,6,7]
print(cmn_elements(nums1,nums2))

#or using set operations
nums1=[1,2,3,4,5]
nums2=[1,3,5,6,7]
s1=set(nums1)
s2=set(nums2)
s3=s1 & s2   #s1.intersection(s2)
print(list(s3))