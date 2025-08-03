def solve(index, endindex, slices, n):
    # base case
    if n == 0 or index > endindex:
        return 0

    take = slices[index] + solve(index + 2, endindex, slices, n - 1)

    notTake = 0 + solve(index + 1, endindex, slices, n)

    return max(take, notTake) 

def solveMem(index, endindex, slices, n, dp):
    # base case
    if n == 0 or index > endindex:
        return 0
    
    if dp[index][n] != -1:
        return dp[index][n]

    take = slices[index] + solveMem(index + 2, endindex, slices, n - 1, dp)

    notTake = 0 + solveMem(index + 1, endindex, slices, n, dp)

    dp[index][n] = max(take, notTake)
    return dp[index][n]

def solveTab(slices):
    k = len(slices)

    # step 1: create dp array
    dp1 = [[0] * (k + 2) for _ in range(k + 2)]
    dp2 = [[0] * (k + 2) for _ in range(k + 2)]

    # step 2: base case analysis and update
    
    # step 3: loop decide

    for index in range(k - 2, -1, -1):
        for n in range(1, k // 3 + 1):
            take = slices[index] + dp1[index + 2][n - 1]

            notTake = 0 + dp1[index + 1][n]

            dp1[index][n] = max(take, notTake)
    
    case1 =  dp1[0][k // 3]

    for index in range(k - 1, 0, -1):
        for n in range(1, k // 3 + 1):
            take = slices[index] + dp2[index + 2][n - 1]

            notTake = 0 + dp2[index + 1][n]

            dp2[index][n] = max(take, notTake)
    
    case2 =  dp2[1][k // 3]

    return max(case1, case2)

def solveSo(slices):
    k = len(slices)

    # step 1: create dp array
    # dp1 = [[0] * (k + 2) for _ in range(k + 2)]
    # dp2 = [[0] * (k + 2) for _ in range(k + 2)]
    prev1 = [0] * (k + 2)
    curr1 = [0] * (k + 2)
    next1 = [0] * (k + 2)

    prev2 = [0] * (k + 2)
    curr2 = [0] * (k + 2)
    next2 = [0] * (k + 2)
    # step 2: base case analysis and update
    
    # step 3: loop decide
    for index in range(k - 2, -1, -1):
        for n in range(1, k // 3 + 1):
            take = slices[index] + next1[n - 1]

            notTake = 0 + curr1[n]

            prev1[n] = max(take, notTake)
        
        next1 = curr1.copy()
        curr1 = prev1.copy()
    
    case1 =  curr1[k // 3]

    for index in range(k - 1, 0, -1):
        for n in range(1, k // 3 + 1):
            take = slices[index] + next2[n - 1]

            notTake = 0 + curr2[n]

            prev2[n] = max(take, notTake)

        next2 = curr2.copy()
        curr2 = prev2.copy()
    
    case2 =  curr2[k // 3]

    return max(case1, case2)

def pizzaSlicess(slices):
    # k = len(slices)
    # case1 = solve(0, k - 2, slices, k / 3)
    # case2 = solve(1, k - 1, slices, k / 3)
    # return max(case1, case2)

    # dp1 = [[-1] * k for _ in range(k)]
    # case1 = solveMem(0, k - 2, slices, k // 3, dp1)

    # dp2 = [[-1] * k for _ in range(k)]
    # case2 = solveMem(1, k - 1, slices, k // 3, dp2)

    # return max(case1, case2)

    # return solveTab(slices)

    return solveSo(slices)

# slices = [1,2,3,4,5,6]
slices = [3,4,5,1,6,7,8,2,9]
print(pizzaSlicess(slices))