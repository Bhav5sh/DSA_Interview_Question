def solve(left, right, arr, maxi):
    # base case
    if left ==  right: # only one leaf node
        return 0
    
    ans = float('inf')

    for i in range(left, right):
        ans = min(ans, maxi[(left, i)] * maxi[(i + 1, right)] + solve(left, i, arr, maxi) + solve(i + 1, right, arr, maxi))

    return ans

def solveMem(left, right, arr, maxi, dp):
    # base case
    if left == right: # only one leaf node
        return 0
    
    if dp[left][right] != -1:
        return dp[left][right]
    
    ans = float('inf')

    for i in range(left, right):
        ans = min(ans, maxi[(left, i)] * maxi[(i + 1, right)] + solveMem(left, i, arr, maxi, dp) + solveMem(i + 1, right, arr, maxi, dp))

    dp[left][right] = ans
    return dp[left][right]

def solveTab(arr, maxi):        # wrong answer
    n = len(arr)
    # step 1: create dp array
    dp = [[0] * (n + 2) for _ in range(n + 2)]

    # step 2: base case analysis and update

    # step 3: loop decide
    for left in range(n - 1, -1, -1):
        for right in range(0, left + 1):
            if left == right:
                continue

            ans = float('inf')
            for i in range(left, right, -1):
                # print(maxi[(right, i)], maxi[(i + 1, left)])
                ans = min(ans, maxi[(i, left)] * maxi[(right, i - 1)] + dp[i][left] + dp[right][left])

            dp[left][right] = ans
    print(dp)
    return dp[0][1]
            
def minimumCostTreeFromLeafvalues(arr):
    n = len(arr)
    maxi = {}

    for i in range(n):
        maxi[(i,i)] = arr[i]
        for j in range(i + 1, n):
            maxi[(i, j)] = max(arr[j], maxi[(i, j - 1)])
    
    # return solve(0, n - 1, arr, maxi)

    # dp = [[-1] * (n + 1) for _ in range(n + 1)]
    # return solveMem(0, n - 1, arr, maxi, dp)
    # print(maxi)
    return solveTab(arr, maxi)

arr = [3,6,4,7,2,5] 
print(minimumCostTreeFromLeafvalues(arr))