def palindrome_num(text):
    rev=""
    temp=text
    for ch in text:
        rev=ch+rev
    if temp==rev:
        return "Palindrome"
    else:
        return "not palindrome"

text="madam"
print(palindrome_num(text))