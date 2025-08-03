def solve(n, target):
    # base case
    if target < 0:
        return 0
    
    if target == 0:
        return 1
    
    ans = 0
    for i in range(1, n + 1):
        ans = ans + solve(n, target - i)
    
    return ans

def solveMem(n, target, dp):
    # base case
    if target < 0:
        return 0
    
    if target == 0:
        return 1
    
    if dp[target] != -1:
        return dp[target]
    
    ans = 0
    for i in range(1, n + 1):
        ans = ans + solveMem(n, target - i, dp)
    
    dp[target] = ans
    return dp[target]

def solveTab(n, target):
    # step 1: create dp array
    dp = [0] * (target + 1)

    # step 2: base case analysis and update
    dp[0] = 1

    # step 3: loop decide
    for i in range(1, target + 1):
        ans = 0
        for j in range(1, n + 1):
            if i - j >= 0:
                ans = ans + dp[i - j]

        dp[i] = ans

    return dp[target]
  
def combinationSum(n, target):
    # return solve(n, target)

    # dp = [-1] * (target + 1)
    # return solveMem(n, target, dp)

    return solveTab(n, target)


n = 2
target = 3
print(combinationSum(n, target))