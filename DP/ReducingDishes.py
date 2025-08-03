def solve(satification, index, time):
    # base case
    if index == len(satification):
        return 0
    
    include = satification[index] * (time + 1) + solve(satification, index + 1, time + 1)

    exclude = 0 + solve(satification, index + 1, time)

    return max(include, exclude)

def solveMem(satification, index, time, dp):
    # base case
    if index == len(satification):
        return 0
    
    if dp[index][time] != -1:
        return dp[index][time]
    
    include = satification[index] * (time + 1) + solveMem(satification, index + 1, time + 1, dp)

    exclude = 0 + solveMem(satification, index + 1, time, dp)

    dp[index][time] = max(include, exclude)
    return dp[index][time]

def solveTab(satification):
    n = len(satification)
    # stape 1: create dp array
    dp = [[0] * (n + 1) for _ in range(n + 1)]

    # step 2: base case analysis & update

    # step 3: loop decide
    for index in range(n - 1, -1, -1):
        for time in range(index, -1, -1):
            include = satification[index] * (time + 1) + dp[index + 1][time + 1]

            exclude = 0 + dp[index + 1][time]

            dp[index][time] = max(include, exclude)

    return dp[0][0]

def solveSpaceOptimization(satification):
    n = len(satification)
    # stape 1: create dp array
    # dp = [[0] * (n + 1) for _ in range(n + 1)]

    curr = [0] * (n + 1)
    next = [0] * (n + 1)

    # step 2: base case analysis & update

    # step 3: loop decide
    for index in range(n - 1, -1, -1):
        for time in range(index, -1, -1):
            include = satification[index] * (time + 1) + next[time + 1]

            exclude = 0 + next[time]

            curr[time] = max(include, exclude)

        next = curr.copy()

    # print(next)
    # print(curr)
    return next[0]

def reducingDishes(satification):
    satification.sort()
    n = len(satification)
    # return solve(satification, 0, 0)

    # dp = [[-1] * (n + 1) for _ in range(n + 1)]
    # return solveMem(satification, 0, 0, dp)

    # return solveTab(satification)

    return solveSpaceOptimization(satification)

# satification = [-1,-8,0,5,-9]
satification = [4,0,-1]
print(reducingDishes(satification))
