#Find the sum of digits of a number
def sum_of_digits(nums):
    digit=0
    for num in nums:
        digit +=num
    return digit
nums=[1,2,3,4]
print(sum_of_digits(nums))
