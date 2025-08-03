import bisect

def solveOptimaly(n, arr):      # T.C --> O(N log(N))   S.C --> O(N)
    if n == 0:
        return 0
    
    ans = []
    ans.append(arr[0])

    for i in range(1, n):
        if arr[i] > ans[-1]:
            ans.append(arr[i])
        else:
            # find index of just bada number or equal of element arr[i] in ans
            index = bisect.bisect_left(ans, arr[i])     # log(N)
            ans[index] = arr[i]
    
    return len(ans)

def longestIncreasingSubsequence(arr):
    n = len(arr)
    return solveOptimaly(n, arr)

arr = [5,8,3,7,9,1]
arr = [9,1,10,4,21,13,6,89,31,90]
print(longestIncreasingSubsequence(arr))