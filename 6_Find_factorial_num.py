def factorial_num(num):
    if num==1:
        return 1
    else:
        return num*factorial_num(num-1)

print(factorial_num(5))