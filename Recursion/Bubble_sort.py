def findSort(arr, n):
    # base case
    if n==0 or n==1:
        return 
    
    # 1 case solve ker liye
    for i in range(0, n-1):
        if arr[i] > arr[i+1]:
            arr[i], arr[i+1] = arr[i+1], arr[i]

    # rescursive call
    findSort(arr, n-1)

    

arr = [2,5,8,9,5,1,7,6]
n = len(arr)
findSort(arr, n)

print('sorted arr', arr)