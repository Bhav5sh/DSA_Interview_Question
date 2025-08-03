# from collections import defaultdict

def solve(index, diff, arr):
    # base case
    if index < 0:
        return 0
    
    ans = 0
    for j in range(index - 1, -1 , -1):
        if arr[index] - arr[j] == diff:
            ans = max(ans, 1 + solve(j, diff, arr))

    return ans

def solveMem(index, diff, arr, dp):             # wrong ans
    # base case
    if index < 0:
        return 0
    
    # if dp[index].get(diff, False):
    if dp[index].get(diff, 0) != 0:
        print('from here', dp[index][diff])
        return dp[index][diff]
    
    ans = 0
    for j in range(index - 1, -1 , -1):
        if arr[index] - arr[j] == diff:
            ans = max(ans, 1 + solveMem(j, diff, arr, dp))
    
    print(index, diff, ans)
    dp[index][diff] = ans
    return dp[index][diff]

def solveTab(arr):
    n = len(arr)
    # step 1: create dp array
    dp = [{}] * (n + 1)
    ans = 0
    for i in range(1, n):
        for j in range(i):
            diff = arr[i] - arr[j]
            cnt = 1
            if dp[i].get(diff, 0):
                cnt = dp[i][diff]

            dp[i][diff] = 1 + cnt

            ans = max(ans, dp[i][diff])
    return ans

def longestArithmeticSubsequence(arr):
    n = len(arr)

    if n <= 2:
        return n
    
    # ans = 0
    # for i in range(n):
    #     for j in range(i + 1, n):
    #         ans = max(ans, 2 + solve(i, arr[j] - arr[i], arr))

    # return ans

    dp = [{}]*(n + 1)
    # print(dp)
    ans = 0
    for i in range(n):
        for j in range(i + 1, n):
            diff = arr[j] - arr[i]
            ans = max(ans, 2 + solveMem(i, diff, arr, dp))
            
    # print(dp)
    return ans  

    # return solveTab(arr)

arr = [1,7,10,13,14,19]
print(longestArithmeticSubsequence(arr))