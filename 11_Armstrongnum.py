"""An Armstrong number (also called a narcissistic number) is a number that equals the sum of its own digits, each raised 
to the power of the total number of digits.
How It Works
To check if a number n with d digits is an Armstrong number:
1. Count the total number of digits (d).
2. Take each digit and raise it to the power of d.
3. Add those powered values together.
4. Compare the sum to the original number—if they match, it is an Armstrong number.

Examples

• 153 (3 digits → d = 3):
\(1^{3}+5^{3}+3^{3}=1+125+27=153\)"""
def is_armstrong(num: int) -> bool:
    original = num
    length = len(str(num))
    arm_sum = 0
    while num > 0:
        last = num % 10
        arm_sum += last ** length
        num = num // 10
    return arm_sum == original

print(is_armstrong(153))  # True

#without string conversion
def is_Armstrong(num:int)->bool:
    if num<0:
        return False
    if num==0:
        return True

    temp=num
    length=0
    while num>0:
        length+=1
        num //=10

    temp=num
    total = 0
    while temp>0:
        digit=temp%10
        total += digit**length
        temp//=10
    return total==num

print(is_Armstrong(153))