def linear_search(arr, size, k):
    # base case
    if size == 0:
        return False
    
    if  arr[0] == k:
        return True
    else:
        remaining_part = linear_search(arr[1:], size-1,k)
        return remaining_part


arr = [2,7,9,6,4,5,3,10,1]
size = len(arr)
key = 100
ans  =  linear_search(arr, size, key)
if ans:
    print('present')
else:
    print('Appsent')