def reverse_str(txt):
    rev=""
    for ch in txt:
        rev=ch+rev
    return rev
tet="Python programming"
print(reverse_str(tet))

#using slicing
text="hello world"
print(text[::-1])