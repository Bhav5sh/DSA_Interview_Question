def solve(dice, faces, target):
    # base case
    if target < 0:
        return 0
    
    if dice == 0 and target != 0:
        return 0
    
    if target == 0 and dice != 0:
        return 0

    if dice == 0 and target == 0:
        return 1

    ans = 0

    for i in range(1, faces + 1):
        ans = ans + solve(dice - 1, faces, target - i) 
    
    return ans

def solveMem(dice, faces, target, dp):
    # base case
    if target < 0:
        return 0
    
    if dice == 0 and target != 0:
        return 0
    
    if target == 0 and dice != 0:
        return 0

    if dice == 0 and target == 0:
        return 1
    
    if dp[dice][target] != -1:
        return dp[dice][target]

    ans = 0

    for i in range(1, faces + 1):
        ans = ans + solveMem(dice - 1, faces, target - i, dp) 
    
    dp[dice][target] = ans
    return dp[dice][target]

def solveTab(d, f, t):
    # step 1: create dp array
    dp = [[0] * (t + 1) for _ in range(d + 1)]

    # step 2: base case analysis and update
    dp[0][0] = 1

    # step 3: loop decide
    for dice in range(1, d + 1):
        for target in range(1, t + 1):
            ans = 0
            for i in range(1, f + 1):
                if target - i >= 0:
                    ans = ans + dp[dice - 1][target - i] 
            
            dp[dice][target] = ans
    
    return dp[d][t]
    
def solveSo(d, f, t):
    # step 1: create dp array
    # dp = [[0] * (t + 1) for _ in range(d + 1)]

    curr = [0] * (t + 1)
    prev = [0] * (t + 1)

    # step 2: base case analysis and update
    prev[0] = 1

    # step 3: loop decide
    for dice in range(1, d + 1):
        for target in range(1, t + 1):
            ans = 0
            for i in range(1, f + 1):
                if target - i >= 0:
                    ans = ans + prev[target - i] 
            
            curr[target] = ans

        prev = curr.copy()

    return prev[t]

def numberOfDiceRolles(N, M, X):
    # return solve(N, M, X)

    # dp = [[-1] * (X + 1) for _ in range(N + 1)]
    # return solveMem(N, M, X, dp)

    # return solveTab(N, M, X)

    return solveSo(N, M, X)

N = 3
M = 2
# M = 5
X = 6
# X = 12
print(numberOfDiceRolles(N, M, X))