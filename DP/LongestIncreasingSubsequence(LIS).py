def solve(n, arr, curr, prev):
    # base case
    if curr == n:
        return 0
    
    # include
    take = 0
    if prev == -1 or arr[curr] > arr[prev]:
        take = 1 + solve(n, arr, curr + 1, curr)
    
    # exclude
    notTake = 0 + solve(n, arr, curr + 1, prev)

    return max(take, notTake)

def solveMem(n, arr, curr, prev, dp):
    # base case
    if curr == n:
        return 0
    
    if dp[curr][prev + 1] != -1:
        return dp[curr][prev + 1]
    
    # include
    take = 0
    if prev == -1 or arr[curr] > arr[prev]:
        take = 1 + solveMem(n, arr, curr + 1, curr, dp)
    
    # exclude
    notTake = 0 + solveMem(n, arr, curr + 1, prev, dp)

    dp[curr][prev + 1] = max(take, notTake)
    return dp[curr][prev + 1]

def solveTab(arr):
    n = len(arr)
    # step 1: create dp array
    dp = [[0] * (n + 1) for _ in range(n + 1)]

    # step 2: base case analysis and update

    # step 3: loop decide

    for curr in range(n - 1, -1, -1):
        for prev in range(curr - 1, -2, -1):
            # include
            take = 0
            if prev == -1 or arr[curr] > arr[prev]:
                take = 1 + dp[curr + 1][curr + 1]
            
            # exclude
            notTake = 0 + dp[curr + 1][prev + 1]

            dp[curr][prev + 1] = max(take, notTake)

    return dp[0][0]

def solveSo(arr):
    n = len(arr)
    # step 1: create dp array
    # dp = [[0] * (n + 1) for _ in range(n + 1)]

    curr = [0] * (n + 1)
    next = [0] * (n + 1)

    # step 2: base case analysis and update

    # step 3: loop decide
    for i in range(n - 1, -1, -1):
        for j in range(i - 1, -2, -1):
            # include
            take = 0
            if j == -1 or arr[i] > arr[j]:
                take = 1 + next[i + 1]
            
            # exclude
            notTake = 0 + next[j + 1]

            curr[j + 1] = max(take, notTake)

        next = curr

    return next[0]

def longestIncreasingSubsequence(arr):
    n = len(arr)
    # return solve(n, arr, 0, -1)

    # dp = [[-1] * (n + 1) for _ in range(n + 1)]
    # return solveMem(n, arr, 0, -1, dp)

    # return solveTab(arr)

    return solveSo(arr)

arr = [5,8,3,7,9,1]
# arr =  [9,1,10,4,21,13,6,89,31,90]
print(longestIncreasingSubsequence(arr))

