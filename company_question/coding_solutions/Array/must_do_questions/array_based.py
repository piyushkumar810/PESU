'''
Section 1 – Basic array questions
Easy

No.	Problem	LeetCode
1	Find the largest element in an array	   Basic
2	Find the second largest element	           Basic
3	Reverse an array	                       Basic
4	Check if an array is sorted	               Basic
5	Remove duplicates from a sorted array	   26
6	Move all zeros to the end	               283
7	Find the missing number	                   268
8	Find the element that appears only once	   136


Section 2 – Important array problems
Easy–Medium

No.	Problem	LeetCode
9	Two Sum	                                      1
10	Best Time to Buy and Sell Stock	              121
11	Contains Duplicate	                          217
12	Majority Element	                          169
13	Find All Numbers Disappeared in an Array	  448
14	Intersection of Two Arrays	                  349
15	Merge Sorted Array	                          88
16	Rotate Array	                              189

Section 3 – Frequently asked medium problems
Medium

No.	Problem	LeetCode
17	Maximum Subarray (Kadane's Algorithm)	       53
18	Product of Array Except Self	               238
19	3Sum	                                       15
20	Container With Most Water	                   11
21	Sort Colors                                    75
22	Subarray Sum Equals K	                       560
23	Find the Duplicate Number	                   287
24	Trapping Rain Water	                           42
25	Maximum Product Subarray	                   152


-------------------------My recommended practice order
For your fresher/internship preparation, start with these 10:
1. Two Sum
2. Move Zeros
3. Best Time to Buy and Sell Stock
4. Remove Duplicates from Sorted Array
5. Missing Number
6. Majority Element
7. Maximum Subarray
8. Rotate Array
9. Container With Most Water
10. Product of Array Except Self
'''

#1 Find the largest element in an array
def largest():
    arr=[1,45,21,65,23,65,3,23]

    greatest=arr[0]
    for i in range(1,len(arr)):
        if(arr[i]>greatest):
            greatest=arr[i]

    print(greatest)

largest()

# Find the second largest element
def second_largest():
    arr=[1,45,21,65,23,65,3,23]

    largest=sec_largest=float("-inf")
    for i in range(len(arr)):
        if(arr[i]>largest):
            sec_largest=largest
            largest=arr[i]

        elif(largest>arr[i]>sec_largest):
            sec_largest=arr[i]

    print(sec_largest)

second_largest()

        
# Reverse an array
def rev():
    arr=[1,2,3,4,5,6,78]
    reversed_array=arr[::-1]
    print(reversed_array)
rev()
# ------------or using two pointer
def rev_arr():
    arr=[1,2,3,4,5,6,78]
    left=0
    right=len(arr)-1
    while(left<right):
        arr[left], arr[right]=arr[right], arr[left]
        left=left+1
        right=right-1
    print(arr)

rev_arr()


# Check if an array is sorted
def check_sorted():
    arr = [1, 3, 4, 56, 67, 89, 97, 100]

    for i in range(len(arr)-1):
        if arr[i] > arr[i+1]:
            print("Array is not sorted")
            return

    print("Array is sorted")

check_sorted()



# Remove duplicates from a sorted array
# 1st approach easy one -> taking empty list
def remove_duplicate():
    arr=[1,4,4,8,9,12,12,14,18,18,100,100,100]
    new_arr=[]

    for i in range(len(arr)):
        if(arr[i] not in new_arr):
            new_arr.append(arr[i])
    print(new_arr)

remove_duplicate()
# 2nd approach -> two pointer
def second_approach_remove_duplicate():
    arr=[1,4,4,8,9,12,12,14,18,18,100,100,100]
    