def palindrom_number():
    n=int(input("enter a number"))
    d=n
    s=0

    while(d!=0):
        r=n%10
        d=n/10
        s=s*10+r

    if(n==s):
        print("yes", n ,"is pallindrom")
    else:
        print(n,"is not an pallindrom number")

palindrom_number()