def solve(n, segments):
    # base case
    if n < 0:
        return float('-inf')
    
    if n == 0:
        return 0
    
    ans = float('-inf')
    for segment in segments:
        ans = max(ans, 1 + solve(n - segment, segments))
    
    return ans

def solveMem(n, segments, dp):
    # base case
    if n < 0:
        return float('-inf')
    
    if n == 0:
        return 0
    
    if dp[n] != -1:
        return dp[n]
    
    ans = float('-inf')
    for segment in segments:
        ans = max(ans, 1 + solveMem(n - segment, segments, dp))
    
    dp[n] = ans
    return dp[n]

def solveTab(n, segements):
    # step 1: crete dp array
    dp = [float('-inf')] * (n + 1)
    # step 2: base case analysis and update
    dp[0] = 0

    # step 3: loop decide
    for i in range(1, n + 1):
        ans = float('-inf')
        for segment in segments:
            if i - segment >= 0:
                ans = max(ans, 1 + dp[i - segment])
        
        dp[i] = ans

    return dp[n]

def Cut_rod(n, segments):
    # res = solve(n, segments)
    # return 0 if res == float('-inf') else res

    # dp = [-1] * (n + 1)
    # res = solveMem(n, segments, dp)
    # return 0 if res == float('-inf') else res

    res = solveTab(n, segments)
    return 0 if res == float('-inf') else res
    
n = 7
segments = [5,2,2]
print(Cut_rod(n, segments))