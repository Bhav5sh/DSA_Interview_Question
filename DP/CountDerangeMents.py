mod = 10 ** 9 + 7

def solve(n):
    # base case
    if n == 1:
        return 0
    
    if n == 2:
        return 1
    
    return ((n - 1) * (solve(n - 2) + solve(n - 1))) % mod

def solveMem(n, dp):
    # base case
    if n == 1:
        return 0
    
    if n == 2:
        return 1
    
    if dp[n] != -1:
        return dp[n]
    
    dp[n] = ((n - 1) * (solveMem(n - 2, dp) + solveMem(n - 1, dp))) % mod
    return dp[n]

def solveTab(n):
    # step 1: create dp array
    dp = [0] * (n + 1)

    # step 2: base case analysis and update
    dp[2] = 1

    #  step 3: loop decide
    for i in range(3, n + 1):
        dp[i] = ((i - 1) * (dp[i - 2] + dp[i - 1])) % mod

    return dp[n]

def solveSo(n):
    # step 2: base case analysis and update
    prev1 = 1
    prev2 = 0

    #  step 3: loop decide
    for i in range(3, n + 1):
        curr = ((i - 1) * (prev2 + prev1)) % mod
        prev2 = prev1
        prev1 = curr

    return prev1

def count_DerangeMents(n):
    # return solve(n)
    
    # dp = [-1] * (n + 1)
    # return solveMem(n, dp)

    # return solveTab(n)

    return solveSo(n)

n = 3
print(count_DerangeMents(n))