def solve(index, arr, N, target):
    # base case
    if index >= N:
        return 0
    
    if target < 0:
        return 0
    
    if target == 0:
        return 1
    
    incl = solve(index + 1, arr, N, target - arr[index])

    excl = 0 + solve(index + 1, arr, N, target)

    return (incl or excl)

def solveMem(index, arr, N, target, dp):
    # base case
    if index >= N:
        return 0
    
    if target < 0:
        return 0
    
    if target == 0:
        return 1
    
    if dp[index][target] != -1:
        return dp[index][target]
    
    incl = solveMem(index + 1, arr, N, target - arr[index], dp)

    excl = 0 + solveMem(index + 1, arr, N, target, dp)

    dp[index][target] = (incl or excl)
    return dp[index][target]

def solveTab(arr, N, total):
    # step 1: create dp array
    # dp = [[0] * (t + 1) for _ in range(N + 1)]

    dp = [[0] * (total + 1) for _ in range(N + 1)]

    # step 2: base case analysis and upadate
    for i in range(N + 1):
        dp[i][0] = 1
    
    # step 3: loop decide
    for index in range(N - 1, -1, -1):
        for target in range(1, total // 2 + 1):
            incl = 0
            if target - arr[index] >= 0:
                incl = dp[index + 1][target - arr[index]]

            excl = 0 + dp[index + 1][target]
        

            dp[index][target] = (incl or excl)

    return dp[0][total // 2]

def solveSo(arr, N, total):
    # step 1: create dp array

    # dp = [[0] * (total + 1) for _ in range(N + 1)]

    curr = [0] * (total + 1)
    next = [0] * (total + 1)

    # step 2: base case analysis and upadate
    # for i in range(N + 1):
    #     dp[i][0] = 1

    curr[0] = 1
    next[0] = 1

    # step 3: loop decide
    for index in range(N - 1, -1, -1):
        for target in range(1, total // 2 + 1):
            incl = 0
            if target - arr[index] >= 0:
                incl = next[target - arr[index]]

            excl = 0 + next[target]
        

            curr[target] = (incl or excl)
        
        next = curr.copy()

    return next[total // 2]

def partitionEqualSubsetsSum(N, arr):
    total = sum(arr)
    if total & 1:
        return 0
    
    target = total // 2
    # return solve(0, arr, N, target)

    # dp = [[-1] * (target + 1) for _ in range(N)]
    # return solveMem(0, arr, N, target, dp)

    # return solveTab(arr, N, target)
    # return solveTab(arr, N, total)

    return solveSo(arr, N, total)

N = 4
arr = [1,5,11,5]
# N = 3
# arr = [1,3,5]
print(partitionEqualSubsetsSum(N, arr))