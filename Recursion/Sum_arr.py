def get_sum(arr, size):
    # base case
    if size ==  0:
        return 0
    
    if size == 1:
        return arr[0]
    
    remaining_part = get_sum(arr[1:],size-1)
    ans =  arr[0] + remaining_part

    return ans

arr = [9,9,9,9,9,9]
size = len(arr)

print("sum of arr", get_sum(arr,size))