mod = 10 ** 9 + 7

def solve(n, k):
    # base case
    if n == 1:
        return k
    
    if n == 2:
        return k + k * (k - 1)

    return  (((k - 1) * solve(n - 2, k)) % mod + ((k - 1) * solve(n - 1, k)) % mod) % mod 

def solveMem(n, k, dp):
    # base case
    if n == 1:
        return k
    
    if n == 2:
        return k + k * (k - 1)
    
    if dp[n] != -1:
        return dp[n]

    dp[n] = (((k - 1) * solveMem(n - 2, k, dp)) % mod + ((k - 1) * solveMem(n - 1, k, dp)) % mod) % mod 
    return dp[n]

def solveTab(n, k):
    # step 1: create dp array
    dp = [0] * (n + 1)

    # step 2: base case analysis and update
    dp[1] = k
    dp[2] = k + k * (k - 1) 

    # step 3: loop decide
    for i in range(3, n + 1):
        dp[i] = (((k - 1) * dp[i - 2]) % mod + ((k - 1) * dp[i - 1]) % mod) % mod

    return dp[n]

def solveSo(n, k):
    # step 1: create dp array
    # dp = [0] * (n + 1)

    # step 2: base case analysis and update
    prev2 = k
    prev1 = k + k * (k - 1) 

    # step 3: loop decide
    for i in range(3, n + 1):
        curr = (((k - 1) * prev2) % mod + ((k - 1) * prev1) % mod) % mod
        prev2 = prev1
        prev1 = curr

    return prev1

def NinjeAndFence(n, k):
    # return solve(n, k)

    # dp = [-1] * (n + 1)
    # return solveMem(n, k, dp)

    # return solveTab(n, k)

    return solveSo(n, k)

n = 3
k = 3
print(NinjeAndFence(n, k))