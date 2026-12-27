#finding the common elements in two lists
def common(num1,num2):
    num3=[]
    for i in num1:
        if i in num2 and i not in num3:
            num3.append(i)
    return num3

num1=[1,2,3,4,5]
num2=[2,3,5,6,7]
print(common(num1,num2))
#using set operations
s1=set(num1)
s2=set(num2)
print(list(s1 & s2))