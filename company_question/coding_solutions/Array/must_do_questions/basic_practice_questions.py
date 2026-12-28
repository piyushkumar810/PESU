# even and odd
def even_and_odd():
    n=int(input("enteer a number"))
    if(n%2==0):
        print(n, "is even number")
    else:
        print(n, "is an odd number")

even_and_odd()


# Prime Number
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