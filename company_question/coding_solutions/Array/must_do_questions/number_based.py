# even and odd
def even_and_odd():
    n=int(input("enteer a number"))
    if(n%2==0):
        print(n, "is even number")
    else:
        print(n, "is an odd number")

even_and_odd()


# Prime Number-> (1 and itself)
def is_prime(n):
    if n <= 1:
        return False

    if n == 2:
        return True

    if n % 2 == 0:
        return False

    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False

    return True

n = 29
if is_prime(n):
    print("Prime Number")
else:
    print("Not a Prime Number")


# Palindrome Number -(121)
def palindrome_number():
    n = int(input("Enter a number: "))
    d = n
    s = 0

    while d != 0:
        r = d % 10
        d = d // 10
        s = s * 10 + r

    if n == s:
        print("Yes", n, "is a palindrome")
    else:
        print(n, "is not a palindrome number")

palindrome_number()

# Armstrong Number (eg:- 153 => 1^3+5^3+3^3=153)
def armstrong_number():
    n = int(input("Enter a number: "))
    d=n
    s=0

    while(d!=0):
        r=d%10
        d=d//10
        s=s+r**3

    if(n==s):
        print("yes, your", n, "is armstrong number")
    else:
        print("no it is not armstorong number")

armstrong_number()

# Reverse a Number ()
def reverse_number():
    n=int(input("enter any number"))
    d = n
    s = 0
    
    while d != 0:
        r = d % 10
        d = d // 10
        s = s * 10 + r

    print("reversed number is = ", s)

reverse_number()

# Factorial of a Number
def factorial():
    n=int(input("enter any number"))
    f=1
    while(n!=0):
        f=f*n
        n=n-1

    print("factorial is= ", f)

factorial()


# Fibonacci Series (eg: 0 1 1 2 3 5 8 ...)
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


# Sum of Digits
