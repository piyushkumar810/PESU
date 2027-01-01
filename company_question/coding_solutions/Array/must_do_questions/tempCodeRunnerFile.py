def remove_duplicate():
    arr=[1,4,4,8,9,12,12,14,18,18,100,100,100]
    new_arr=[]

    for i in range(len(arr)):
        if(arr[i] not in new_arr):
            new_arr.append(arr[i])

    print(new_arr)

remove_duplicate()