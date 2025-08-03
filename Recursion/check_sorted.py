def is_sorted(arr,size):

    # base case
    if size == 1 or size == 0:
        return True 

    if  arr[0] > arr[1]:
        return False
    else:
        remaining_part = is_sorted(arr[1:],size-1)
        return remaining_part


arr = [5,6,7,8,9,10,11,12,13,14,15]
size = len(arr)
print('sorted or not', is_sorted(arr,size))