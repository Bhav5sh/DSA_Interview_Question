def solve(n, cost):
    # base case
    if n == 0:
        return cost[0]

    if n == 1:
        return cost[1]

    return cost[n] + min(solve(n - 1, cost), solve(n - 2, cost)) 

def solveMem(n, cost, dp):
    # base case
    if n == 0:
        return cost[0]

    if n == 1:
        return cost[1]
    
    if dp[n] != -1:
        return dp[n]

    dp[n] = cost[n] + min(solveMem(n - 1, cost, dp), solveMem(n - 2, cost, dp)) 
    return dp[n]


def solveTab(cost):
    n = len(cost)
    # step 1: create dp array
    dp = [0] * (n + 1)
    
    # step 2: base case analysis and update
    dp[0] = cost[0]
    dp[1] = cost[1]

    # step 3: loop decide
    for i in range(2, n):
        dp[i] = cost[i] + min(dp[i - 1], dp[i - 2])
    
    return min(dp[n - 1], dp[n - 2])

def solveSo(cost):
    n = len(cost)

    # step 2: base case analysis and update
    prev2 = cost[0]
    prev1 = cost[1]

    # step 3: loop decide
    for i in range(2, n):
        curr = cost[i] + min(prev1, prev2)
        prev2 = prev1
        prev1 = curr

    return min(prev2, prev1)

def minimunCostClimbingCostStairs(cost):
    n = len(cost)
    # return min(solve(n - 1, cost), solve(n - 2, cost))
    
    # dp = [-1] * (n)
    # return min(solveMem(n - 1, cost, dp), solveMem(n - 2, cost, dp) )

    # return solveTab(cost)
    return solveSo(cost)

# cost = [1,100,1,1,1,100,1,1,100,1]
cost = [10,15,20]
print(minimunCostClimbingCostStairs(cost))