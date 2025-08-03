def reverse(str, i, j):
    # base case
    if i>j:
        return
    str[i],str[j] = str[j],str[i]
    
    # rescursive call
    reverse(str, i+1, j-1)
     

name = 'bhavesh'
name_arr = list(name)
reverse(name_arr, 0, len(name)-1)
print(name)
print()
print('reverse str', ''.join(name_arr))