def solve(n):
    # base case
    if n <= 1:
        return 1

    ans = 0
    for i in range(1, n + 1):
        ans = ans + solve(i - 1) * solve(n - i)
    
    return ans

def solveMem(n, dp):
    # base case
    if n <= 1:
        return 1
    
    if dp[n] != -1:
        return dp[n]

    ans = 0
    for i in range(1, n + 1):
        ans = ans + solveMem(i - 1, dp) * solveMem(n - i, dp)
    
    dp[n] = ans
    return dp[n]

def solveTab(n):
    # step 1: create dp array
    dp = [0] * (n + 1)

    # step 2: base case analysis and update
    dp[0] = 1
    dp[1] = 1

    # step 3: loop deicide
    for i in range(2, n + 1):
        for j in range(1, n + 1):       # j --> root node
            if i - j >= 0:
                dp[i] = dp[i] + dp[j - 1] * dp[i - j]
    
    return dp[n]
           
def uniqueBinarysearchTree(n):
    # return solve(n)

    # dp = [-1] * (n + 1)
    # return solveMem(n, dp)

    return solveTab(n)

n = 4
print(uniqueBinarysearchTree(n))