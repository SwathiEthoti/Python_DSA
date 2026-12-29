def count_digits(num: int) -> int:
    num = abs(num)
    if num == 0:
        return 1
    
    count = 0
    while num > 0:
        count += 1
        num //= 10
    return count

print(count_digits(12345))  # 5
print(count_digits(0))      # 1
print(count_digits(-98))    # 2
