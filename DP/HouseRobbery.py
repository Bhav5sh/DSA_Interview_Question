# def solve(start, end, money):         # traverse left to right
#     # base case
#     if start > end:
#         return 0
    
#     incl = money[start] + solve(start + 2, end , money)
#     excl = 0 + solve(start + 1, end, money)

#     return max(incl, excl)

def solve(start, end, money):
    # base case

    if end < start:
        return 0
    
    if end == start:
        return money[end]
    
    incl = money[end] + solve(start, end - 2, money)
    excl = 0 + solve(start, end - 1, money)

    return max(incl, excl)

def solveMem(start, end, money, dp):
    # base case
    if end < start:
        return 0
    
    if end == start:
        return money[end]
    
    if dp[end] != -1:
        return dp[end]
    
    incl = money[end] + solveMem(start, end - 2, money, dp)
    excl = 0 + solveMem(start, end - 1, money, dp)

    dp[end] = max(incl, excl)
    return dp[end]

def solveTab(money):
    n = len(money)
    #step 1: create dp array
    dp1 = [0] * n
    dp2 = [0] * n

    # step 2: base case analysis
    dp1[0] = money[0]

    # step 3: loop decide
    for end in range(1, n - 1):
        if end - 2 < 0:
            dp1[end - 2] = 0

        incl = money[end] + dp1[end - 2]
        excl = 0 + dp1[end - 1]

        dp1[end] = max(incl, excl)
        
    dp2[1] = money[1]
    for end in range(2, n):
        incl = money[end] + dp2[end - 2]
        excl = 0 + dp2[end - 1]

        dp2[end] = max(incl, excl)

    return max(dp1[n - 2], dp2[n - 1])

def solveSo(money):
    n = len(money)

    prev1 = money[0]
    prev2 = 0 

    for end in range(1, n - 1):

        incl = money[end] + prev2
        excl = 0 + prev1

        curr = max(incl, excl)
        prev2 = prev1
        prev1 = curr
    
    ans1 = prev1

    prev1 = money[1]
    prev2 = 0
    for end in range(2, n):
        incl = money[end] + prev2 
        excl = 0 + prev1

        curr = max(incl, excl)
        prev2 = prev1
        prev1 = curr
    
    ans2 = prev1
    return max(ans1, ans2)

    
def House_Robbery(money):
    n = len(money)
    # return max(solve(0, n - 2, money), solve(1, n - 1, money))

    # dp1 = [-1] * n
    # dp2 = [-1] * n
    
    # return max(solveMem(0, n - 2, money, dp1), solveMem(1, n - 1, money, dp2))

    # return solveTab(money)
    return solveSo(money)

money = [9,8,7,5,2]
print(House_Robbery(money))