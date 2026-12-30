def fibonacci_series():

    n=int(input("enter no of turm you want"))
    a=0
    b=1

    for i in range(n):
        print(a, end=" ")
        c=a+b
        a=b
        b=c

fibonacci_series()
