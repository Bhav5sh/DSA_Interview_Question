def solve(str1, str2, i, j):
    # base case
    if i == len(str1):
        return 0
    
    if j == len(str2):
        return 0
    
    ans = 0
    if str1[i] == str2[j]:  # match
        ans = 1 + solve(str1, str2, i + 1, j + 1)
    else:   # not match
        ans = max(solve(str1, str2, i, j + 1), solve(str1, str2, i + 1, j))
    
    return ans

def solveMem(str1, str2, i, j, dp):
    # base case
    if i == len(str1):
        return 0
    
    if j == len(str2):
        return 0
    
    if dp[i][j] != -1:
        return dp[i][j]
    
    ans = 0
    if str1[i] == str2[j]:  # match
        ans = 1 + solveMem(str1, str2, i + 1, j + 1, dp)
    else:   # not match
        ans = max(solveMem(str1, str2, i, j + 1, dp), solveMem(str1, str2, i + 1, j, dp))
    
    dp[i][j] = ans
    return dp[i][j]

def solveTab(str1, str2):
    n = len(str1)
    # step 1: create dp array
    dp = [[0] * (n + 1) for _ in range(n + 1)]

    # step 2: base case analysis and update

    # step 3: loop decide
    for i in range(n - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            ans = 0
            if str1[i] == str2[j]:  # match
                ans = 1 + dp[i + 1][j + 1]
            else:   # not match
                ans = max(dp[i][j + 1], dp[i + 1][j])
            
            dp[i][j] = ans

    return dp[0][0]

def solveSo(str1, str2):
    n = len(str1)
    # step 1: create dp array
    # dp = [[0] * (n + 1) for _ in range(n + 1)]

    curr = [0] * (n + 1)
    next = [0] * (n + 1)

    # step 2: base case analysis and update

    # step 3: loop decide
    for i in range(n - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            ans = 0
            if str1[i] == str2[j]:  # match
                ans = 1 + next[j + 1]
            else:   # not match
                ans = max(curr[j + 1], next[j])
            
            curr[j] = ans
        
        next = curr.copy()
    
    return next[0]

def longestPalindromicSubsequence(s):
    revStr = s[::-1]
    # return solve(s, revStr, 0, 0)
    n = len(s)
    # dp = [[-1] * n for _ in range(n)]
    # return solveMem(s, revStr, 0, 0, dp)

    # return solveTab(s, revStr)

    return solveSo(s, revStr)

s = 'bbbab'
# s = 'aaaababababaaabbbbbba'
print(longestPalindromicSubsequence(s))