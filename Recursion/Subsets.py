def solve(arr, ans, index, output):
    # base case
    if index >= len(arr):
        ans.append(output[:])  # append a copy of output
        return 
    
    # exclude 
    solve(arr, ans, index + 1, output)

    # include
    element  = arr[index]
    output.append(element)

    solve(arr, ans, index + 1, output)

    # backtrack
    output.pop()

arr = [1,2,3]
ans = []
output = []
index = 0
solve(arr, ans, index, output)

print('Power set is', ans)