def Merge(arr ,s , e):
    mid = (s+e)//2

    # define length
    len1 = mid - s + 1
    len2 = e - mid
    
    # create left and right array
    first  = [0]*len1
    second = [0]*len2

    # fill left and right sorted array
    MainArrayIndex = s
    for i in range(len1):
        first[i] = arr[MainArrayIndex]
        MainArrayIndex += 1
    
    MainArrayIndex = mid + 1
    for i in range(len2):
        second[i] = arr[MainArrayIndex]
        MainArrayIndex += 1

    # merge 2 sorted array
    Index1 = 0
    Index2 = 0
    MainArrayIndex = s
    while Index1 < len1 and Index2 < len2:
        if first[Index1] < second[Index2]:
            arr[MainArrayIndex] = first[Index1]
            Index1 += 1
        else:
            arr[MainArrayIndex] = second[Index2]
            Index2 += 1

        MainArrayIndex += 1

    while Index1 < len1:
            arr[MainArrayIndex] = first[Index1]
            Index1 += 1
            MainArrayIndex += 1
    
    while Index2 < len2:
        arr[MainArrayIndex] = second[Index2]
        Index2 += 1
        MainArrayIndex += 1


    


def MergeSort(arr, s ,e):
    # base case
    if s>=e:
        return
    
    mid = (s + e)//2
    # left sorted part
    MergeSort(arr, s ,mid)

    # right sorted part
    MergeSort(arr, mid + 1 ,e)

    Merge(arr, s ,e)


arr = [2,3,1,6,2,99,3,54,33,21,20]
n = len(arr)
MergeSort(arr, 0 , n-1)

print(arr)