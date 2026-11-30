# Q1. Reverse a string

a="piyush"
reversed_a=a[::-1]
print(reversed_a)

# Q2. Check whether a string is a palindrome
a="NAN"
palindromic_string=a[::-1]
if(a==palindromic_string):
    print("yes pallindrom")
else:
    print("no its not a plandromic psring")

# Q3. Find duplicate elements in a list
list1=[1,2,3,4,5,6,1,4]
list2=set(list1)
if(len(list1)==len(list2)):
    print("no duplicates")
else:
    print("duplicates are there")


'''in question not said to check duplicates are there or not, told to find'''
numbers = [1, 2, 3, 2, 4, 5, 1]

duplicates = []

for num in numbers:
    if numbers.count(num) > 1 and num not in duplicates:
        duplicates.append(num)

print(duplicates)
'''the above code is in O(n^2), the O(n) code'''
numbers = [1, 2, 3, 2, 4, 5, 1]

seen = set()
duplicates = set()

for num in numbers:
    if num in seen:
        duplicates.add(num)
    else:
        seen.add(num)

print(duplicates)