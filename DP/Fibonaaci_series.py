def solve(n):
    # base case
    if n == 0 or n == 1:
        return n

    return solve(n - 2) + solve(n - 1)

def solveMem(n, dp):
    # base case
    if n == 0 or n == 1:
        return n
    
    if dp[n] != -1:
        return dp[n]
    
    dp[n] = solveMem(n - 2, dp) + solveMem(n - 1, dp)
    return dp[n]

def solveTab(n):
    # step  1: crete dp array
    dp = [0] * (n + 1)

    # step 2: base case analysis and update
    dp[0] = 0
    dp[1] = 1

    for i in range(2, n + 1):
        dp[i] = dp[i - 2] + dp[i - 1]

    return dp[n]

def solveSO(n):
    # step  1: crete dp array
    dp = [0] * (n + 1)

    # step 2: base case analysis and update
    prev2 = 0
    prev1 = 1

    for i in range(2, n + 1):
        curr = prev2 + prev1
        # shifting
        prev2 = prev1
        prev1 = curr

    return prev1

def fibonaaci_series(n):
    # return solve(n)

    # dp = [-1] * (n + 1)
    # return solveMem(n, dp)

    # return solveTab(n)

    return solveSO(n)

print(fibonaaci_series(3))
