def solve(start, end):
    # base case
    if start >= end:
        return 0
    
    ans = float('inf')

    for i in range(start, end + 1):
        ans = min(ans, i + max(solve(start, i - 1), solve(i + 1, end)))
    
    return ans

def solveMem(start, end, dp):
    # base case
    if start >= end:
        return 0
    
    if dp[start][end] != -1:
        return dp[start][end]
    
    ans = float('inf')

    for i in range(start, end + 1):
        ans = min(ans, i + max(solveMem(start, i - 1, dp), solveMem(i + 1, end, dp)))
    
    dp[start][end] = ans
    return dp[start][end]

def solveTab(n):
    # step 1: create dp array
    dp = [[0] * (n + 2) for _ in range(n + 2)]

    # step 2: base case analysis and update

    # step 3: loop decide
    for start in range(n, 0, -1):
        for end in range(start, n + 1):
            if start == end:
                continue

            ans = float('inf')
            for i in range(start, end + 1):
                ans = min(ans, i + max(dp[start][i - 1], dp[i + 1][end]))
            
            dp[start][end] = ans

    return dp[1][n]

def guessNumberHigherOrLower(n):
    # return solve(1, n)

    # dp = [[-1] * (n + 1) for _ in range(n + 1)]
    # return solveMem(1, n, dp)
    
    return solveTab(n)

n = 5
print(guessNumberHigherOrLower(n))