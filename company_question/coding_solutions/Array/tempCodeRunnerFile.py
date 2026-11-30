list1=[1,2,3,4,5,6,1,4]
list2=set(list1)
if(len(list1)==len(list2)):
    print("no duplicates")
else:
    print("duplicates are there")