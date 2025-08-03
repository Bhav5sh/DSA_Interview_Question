def solve(values, i, j):
    # base case
    if i + 1 == j:
        return 0
    
    ans = float('inf')
    for k in range(i + 1, j):
        ans = min(ans, values[i] * values[k] * values[j] + solve(values, i, k) + solve(values, k, j))
    
    return ans

def solveMem(values, i, j, dp):
    # base case
    if i + 1 == j:
        return 0
    
    if dp[i][j] != -1:
        return dp[i][j]
    
    ans = float('inf')
    for k in range(i + 1, j):
        ans = min(ans, values[i] * values[k] * values[j] + solveMem(values, i, k, dp) + solveMem(values, k, j, dp))
    
    dp[i][j] = ans
    return dp[i][j]

def solveTab(values):
    n = len(values)
    # step 1: create dp array
    dp = [[0] * n for _ in range((n))]

    # step 2; base case analysis and update

    # step 3: loop decide
    for i in range(n - 1, -1, -1):
        for j in range(i + 2, n):
            ans = float('inf')
            for k in range(i + 1, j):
                ans = min(ans, values[i] * values[k] * values[j] + dp[i][k] + dp[k][j])
            
            dp[i][j] = ans

    return dp[0][n - 1]

def minimumScoreTrinagulation(values):
    n = len(values)
    # return solve(values, 0, len(values) - 1)

    # dp = [[-1] * n for _ in range(n)]
    # return solveMem(values, 0, n - 1, dp)

    return solveTab(values)

values = [5,3,7,4]
# values = [3,5,7,4]
print(minimumScoreTrinagulation(values))