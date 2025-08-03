def solve(string, pattern, i, j):
    # base case
    if i < 0 and j < 0:
        return True
    
    if i >= 0 and j < 0:
        return False
    
    if  i < 0 and j >= 0:
        for k in range(j + 1):
            if pattern[k] != '*':
                return False
        
        return True
    
    if string[i] == pattern[j] or pattern[j] == '?':    # match
        return solve(string, pattern, i - 1, j - 1)
    elif pattern[j] == '*':
        return (solve(string, pattern, i, j - 1) or solve(string, pattern, i - 1, j))
    else:
        return False
    
def solveMem(string, pattern, i, j, dp):
    # base case
    if i < 0 and j < 0:
        return True
    
    if i >= 0 and j < 0:
        return False
    
    if  i < 0 and j >= 0:
        for k in range(j + 1):
            if pattern[k] != '*':
                return False
        
        return True
    
    if dp[i][j] != -1:
        return dp[i][j]
    
    if string[i] == pattern[j] or pattern[j] == '?':    # match
        dp[i][j] = solveMem(string, pattern, i - 1, j - 1, dp)
        return dp[i][j]
    elif pattern[j] == '*':
        dp[i][j] = (solveMem(string, pattern, i, j - 1, dp) or solveMem(string, pattern, i - 1, j, dp))
        return dp[i][j]
    else:
        dp[i][j] = False
        return dp[i][j]

def solveMem1(string, pattern, i, j, dp):   # 1 based indexing
    # base case
    if i == 0 and j == 0:
        return True
    
    if i > 0 and j == 0:
        return False
    
    if  i == 0 and j > 0:
        for k in range(1, j + 1):
            if pattern[k - 1] != '*':
                return False
        
        return True
    
    if dp[i][j] != -1:
        return dp[i][j]
    
    if string[i - 1] == pattern[j - 1] or pattern[j - 1] == '?':    # match
        dp[i][j] = solveMem(string, pattern, i - 1, j - 1, dp)
        return dp[i][j]
    elif pattern[j - 1] == '*':
        dp[i][j] = (solveMem(string, pattern, i, j - 1, dp) or solveMem(string, pattern, i - 1, j, dp))
        return dp[i][j]
    else:
        dp[i][j] = False
        return dp[i][j]
    
def solveTab(string, pattern):
    n = len(string)
    m = len(pattern)
    # step 1: create dp array
    dp = [[0] * (m + 1) for _ in range(n + 1)]

    # step 2: base case analysis and update
    dp[0][0] = True
    
    for j in range(1, m + 1):
        flag = True 
        for k in range(1, j + 1):
            if pattern[k - 1] != '*':
                flag = False
                break

        dp[0][j] = flag

    # step 3: loop decide
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if string[i - 1] == pattern[j - 1] or pattern[j - 1] == '?':    # match
                dp[i][j] = dp[i - 1][j - 1]
            elif pattern[j - 1] == '*':
                dp[i][j] = dp[i][j - 1] or dp[i - 1][j]
            else:
                dp[i][j] = False

    return dp[n][m]

def solveSo(string, pattern):
    n = len(string)
    m = len(pattern)
    # step 1: create dp array
    # dp = [[0] * (m + 1) for _ in range(n + 1)]

    curr = [0] * (m + 1)
    prev = [0] * (m + 1)

    # step 2: base case analysis and update
    prev[0] = True
    
    for j in range(1, m + 1):
        flag = True 
        for k in range(1, j + 1):
            if pattern[k - 1] != '*':
                flag = False
                break

        prev[j] = flag

    # step 3: loop decide
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if string[i - 1] == pattern[j - 1] or pattern[j - 1] == '?':    # match
                curr[j] = prev[j - 1]
            elif pattern[j - 1] == '*':
                curr[j] = curr[j - 1] or prev[j]
            else:
                curr[j] = False
        
        prev = curr.copy()

    return prev[m]

def wildcardPatternMatching(string, pattern):
    # return solve(string, pattern, len(string) - 1, len(pattern) - 1)

    n = len(string)
    m = len(pattern)

    # 0 based indexing
    # dp = [[-1] * m for _ in range(n)]
    # return solveMem(string, pattern, n - 1, m - 1, dp )
    
    # 1 based indexing
    # dp = [[-1] * (m + 1) for _ in range(n + 1)]
    # return solveMem1(string, pattern, n, m, dp)

    # return solveTab(string, pattern)

    return solveSo(string, pattern)

string = 'abcde'
pattern = 'a*c?e'
print(wildcardPatternMatching(string, pattern))