def solve(arr, ans, index):
    # base case
    if index >= len(arr):
        ans.append(arr[:])      # append a copy of  arr
        # ans.append(''.join(arr))  
        return
    
    for j in range(index, len(arr)):
        arr[index], arr[j] = arr[j], arr[index]
        solve(arr, ans, index + 1)
        # backtarck
        arr[index], arr[j] = arr[j], arr[index]

# str = 'abc'
arr = [1,2,3]
# arr = list(str)
ans = []
index = 0
solve(arr, ans, index)
print(ans)