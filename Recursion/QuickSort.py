def partition(arr, s, e):
    # pivot element
    pivot = arr[s]
    cnt = 0
    for i in range(s+1, e+1):
        if arr[i]<=pivot:
            cnt += 1

    # right place
    pivotIndex =  s + cnt
    arr[s], arr[pivotIndex] = arr[pivotIndex], arr[s]


    # left and right part solve kker liya
    i = s
    j = e
    while i < pivotIndex and j > pivotIndex:

        while arr[i] < pivot:
            i+=1

        while arr[j] >  pivot:
            j-=1

        if i < pivotIndex and j > pivotIndex:
            arr[i], arr[j] = arr[j], arr[i]
            i+=1
            j-=1

    return pivotIndex    

def QuickSort(arr, s , e):
    # base case 
    if s>=e:
        return 
    
    # partition
    p = partition(arr, s, e)

    # for left part
    QuickSort(arr, s , p-1)

    # for right part
    QuickSort(arr, p+1 , e)

arr =  [2,4,1,2,99,45,21,20,44,50,100,67,89,42,36,37]
n = len(arr)
QuickSort(arr, 0, n-1)

for val in arr:
    print(val , end=' ') 