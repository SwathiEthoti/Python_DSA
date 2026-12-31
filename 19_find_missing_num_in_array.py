def missing_number(arr:list[int]):
    n=len(arr)
    expected=n*(n+1) // 2
    actualsum=sum(arr)
    return expected-actualsum

print(missing_number([3, 0, 1]))        # 2
print(missing_number([0, 1]))           # 2
print(missing_number([9,6,4,2,3,5,7,0,1]))  # 8