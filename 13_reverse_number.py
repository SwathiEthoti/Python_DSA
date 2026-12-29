def reverse_number(num: int) -> int:
    sign = -1 if num < 0 else 1
    num = abs(num)
    rev = 0
    while num > 0:
        last = num % 10
        rev = rev * 10 + last
        num //= 10
    return sign * rev

print(reverse_number(1234))   # 4321
print(reverse_number(-120))   # -21
