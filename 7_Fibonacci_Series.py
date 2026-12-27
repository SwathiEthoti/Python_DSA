def fibonacci_ser(num):
    a=0
    b=1
    for i in range(num):
        print(a,end=" ")
        a,b=b,a+b
fibonacci_ser(7)