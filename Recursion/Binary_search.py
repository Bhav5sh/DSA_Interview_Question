def check(arr, s, e):
    for i in range(s, e+1):
        print(arr[i], end = ' ')
    print()

def binary_search(arr, s, e , k):
    # base case
    check(arr, s, e)
    # for not found
    if s>e:
        return False
    
    mid = s + (e-s)//2
    print("mid element", arr[mid])
    # for found
    if arr[mid] == k:
        return True

    if arr[mid] < k:
        searchinrighthalf = binary_search(arr, mid+1, e, k)
        return searchinrighthalf
    else:
        seearchinlefthalf = binary_search(arr, s, mid-1, k)
        return seearchinlefthalf
        


arr = [2,6,8,4,9,10,12,7,5]
n = len(arr)
key = 10
arr.sort()  # step 1

print(f'{key} in arr or not {binary_search(arr, 0 , n-1, key)}')