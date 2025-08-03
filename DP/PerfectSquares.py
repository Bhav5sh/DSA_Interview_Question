def solve(n):
    # base case
    if n == 0:
        return 0
    
    ans = float('inf')

    i = 1
    while i * i <= n:
        ans = min(ans, 1 + solve(n - i * i))
        i += 1
    
    return ans

def solveMem(n, dp):
    # base case
    if n == 0:
        return 0
    
    if dp[n] != -1:
        return dp[n]
    
    ans = float('inf')

    i = 1
    while i * i <= n:
        ans = min(ans, 1 + solveMem(n - i * i, dp))
        i += 1
    
    dp[n] = ans
    return dp[n]

def solveTab(n):
    # step 1: create dp array
    dp = [0] * (n + 1)

    # step 2: base case analysis and update

    # step 3: loop decide
    for i in range(1, n + 1):
        ans = float('inf')
        j = 1
        while j * j <= i:
            ans = min(ans, 1 + dp[i - j * j])
            j += 1
        
        dp[i] = ans

    return dp[n]

def perfectSquares(n):
    # return solve(n)

    # dp = [-1] * (n + 1)
    # return solveMem(n, dp)
    return solveTab(n)


n = 100
print(perfectSquares(n))