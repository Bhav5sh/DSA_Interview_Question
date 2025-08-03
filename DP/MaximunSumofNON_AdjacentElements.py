def solve(nums, index):
    # base case
    if index < 0:
        return 0
    
    if index == 0:
        return nums[0]

    incl = nums[index] + solve(nums, index - 2)
    excl = 0 + solve(nums, index - 1)

    return max(incl, excl)

def solveMem(nums, index, dp):
    # base case
    if index < 0:
        return 0
    
    if index == 0:
        return nums[0]

    if dp[index] != -1:
        return dp[index]
    
    incl = nums[index] + solveMem(nums, index - 2, dp)
    excl = 0 + solveMem(nums, index - 1, dp)

    dp[index] = max(incl, excl)
    return dp[index]

def solveTab(nums):
    n = len(nums)
    # step 1: create dp array
    dp = [0] * n
    # step 2: base case analysis
    dp[0] = nums[0]
    
    # step 3: loop decide
    for index in range(1, n):
        if index - 2 < 0:
            dp[index - 2] = 0
            
        incl = nums[index] + dp[index - 2]
        excl = 0 + dp[index - 1]

        dp[index] = max(incl, excl)
    
    return dp[n - 1]

def solveSo(nums):
    n = len(nums)
    prev1 = nums[0]
    prev2 = 0
    
    for index in range(1, n):
        incl = nums[index] + prev2
        excl = 0 + prev1

        curr = max(incl, excl)
        prev2 = prev1
        prev1 = curr
    
    return prev1

def maxSumofNon_AdjElemenets(nums):
    n = len(nums)
    # return solve(nums, n - 1)
    
    # dp = [-1] * n
    # return solveMem(nums, n - 1, dp)

    # return solveTab(nums)

    return solveSo(nums)

# nums = [9,8,7,21,9,24,6]
nums = [9,9,8,7]
print(maxSumofNon_AdjElemenets(nums))