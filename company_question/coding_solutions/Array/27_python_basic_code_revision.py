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


# Q4. Find the second-largest distinct number
numbers = [10, 20, 30, 40, 40]
unique_numbers = list(set(numbers))
unique_numbers.sort(reverse=True)
if len(unique_numbers) >= 2:
    print(unique_numbers[1])
else:
    print("Second-largest number does not exist")

# Q5. Count the frequency of each character
text = "banana"
frequency = {}
for char in text:
    frequency[char] = frequency.get(char, 0) + 1

print(frequency)

# Q6. Find the largest number in a list without using max()
numbers = [10, 50, 20, 80, 30]
largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print(largest)

# Q7. Check whether two strings are anagrams
str1 = "listen"
str2 = "silent"

if sorted(str1) == sorted(str2):
    print("Anagrams")
else:
    print("Not Anagrams")

# Q8. Remove duplicates from a list while preserving order
numbers = [1, 2, 2, 3, 4, 4, 5]
unique = list(dict.fromkeys(numbers))
print(unique)

# Q10. Find the missing number from 1 to N
numbers = [1, 2, 3, 5]
n = 5
expected_sum = n * (n + 1) // 2
actual_sum = sum(numbers)
missing = expected_sum - actual_sum
print(missing)

# questions from linked list
'''
Priority	Topic	                   What interviewer checks
--------------------------------------------------------------------
1	        Reverse Linked List	         Pointer manipulation
2	        Detect Cycle	             Floyd's Cycle Detection
3	        Find Middle Node             Slow and fast pointers
4	        Remove Nth Node from End	 Two-pointer technique
5	        Merge Two Sorted Lists	     Iteration and recursion
6	        Find Intersection	         Pointer switching
7	        Palindrome Linked List	     Reverse second half
8	        Add Two Numbers	             Carry handling
9	        Rotate Linked List	         Pointer connections
10	        Sort Linked List	         Merge Sort
11	        Reverse Nodes in K-Group     Advanced pointer manipulation
12	        LRU Cache	                 Doubly linked list + HashMap
'''