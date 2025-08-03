def solve(mat, i, j, maxi):
    # base case
    if i >= len(mat) or j >= len(mat[0]):
        return 0
    
    right = solve(mat, i, j + 1, maxi)
    digonaly = solve(mat, i + 1, j + 1, maxi)
    down = solve(mat, i + 1, j, maxi)

    if mat[i][j] == 1:
        ans = 1 + min(right, min(digonaly, down))
        maxi[0] = max(maxi[0], ans)
        return ans
    else:
        return 0

def solveMem(mat, i, j, maxi, dp):
    # base case
    if i >= len(mat) or j >= len(mat[0]):
        return 0
    
    right = solveMem(mat, i, j + 1, maxi, dp)
    digonaly = solveMem(mat, i + 1, j + 1, maxi, dp)
    down = solveMem(mat, i + 1, j, maxi, dp)

    if mat[i][j] == 1:
        dp[i][j] = 1 + min(right, min(digonaly, down))
        maxi[0] = max(maxi[0], dp[i][j])
        return dp[i][j]
    else:
        dp[i][j] = 0
        return dp[i][j]
    
def solveTab(mat):
    n = len(mat)
    m = len(mat[0])
    # step 1: create dp array
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    
    maxi = 0
    #  step 2: base case analysis and update

    # step 3: loop decide
    for i in range(n - 1, -1 , -1):
        for j in range(m - 1, -1 , -1):
            right = dp[i][j + 1]
            digonaly = dp[i + 1][j + 1]
            down = dp[i + 1][j]

            if mat[i][j] == 1:
                dp[i][j] = 1 + min(right, min(digonaly, down))
                maxi = max(maxi, dp[i][j])
            else:
                dp[i][j] = 0

    return maxi

def solveSo(mat):
    n = len(mat)
    m = len(mat[0])
    # step 1: create dp array
    # dp = [[0] * (m + 1) for _ in range(n + 1)]

    curr = [0] * (m + 1)
    next = [0] * (m + 1)
    
    maxi = 0
    #  step 2: base case analysis and update

    # step 3: loop decide
    for i in range(n - 1, -1 , -1):
        for j in range(m - 1, -1 , -1):
            right = curr[j + 1]
            digonaly = next[j + 1]
            down = next[j]

            if mat[i][j] == 1:
                curr[j] = 1 + min(right, min(digonaly, down))
                maxi = max(maxi, curr[j])
            else:
                curr[j] = 0

        next = curr

    return maxi

def maximalSquare(mat):
    # maxi = [0]
    # solve(mat, 0, 0, maxi)
    # return maxi[0]

    # dp = [[-1] * len(mat[0]) for _ in range(len(mat))]
    # solveMem(mat, 0, 0, maxi, dp)
    # return maxi[0]

    # return solveTab(mat)

    return solveSo(mat)

mat = [[1,1,1,0],[1,1,1,1], [0,1,1,1], [0,1,1,1]]   
print(maximalSquare(mat))