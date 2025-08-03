def solve(word1, word2, i, j):
    # base case
    if  i == len(word1):
        return len(word2) - j

    if j == len(word2):
        return len(word1) - i
    
    ans = 0
    if word1[i] == word2[j]:    # match
        return solve(word1, word2, i + 1, j + 1)
    else:
        insertAns = 1 + solve(word1, word2, i, j + 1)
        deleteAns = 1 + solve(word1, word2, i + 1, j)
        replaceAns  = 1 + solve(word1, word2, i + 1, j + 1)

        return min(insertAns, min(deleteAns, replaceAns))
    
def solveMem(word1, word2, i, j, dp):
    # base case
    if  i == len(word1):
        return len(word2) - j

    if j == len(word2):
        return len(word1) - i
    
    if dp[i][j] != -1:
        return dp[i][j]
    
    ans = 0
    if word1[i] == word2[j]:    # match
        return solveMem(word1, word2, i + 1, j + 1, dp)
    else:
        insertAns = 1 + solveMem(word1, word2, i, j + 1, dp)
        deleteAns = 1 + solveMem(word1, word2, i + 1, j, dp)
        replaceAns  = 1 + solveMem(word1, word2, i + 1, j + 1, dp)

        ans = min(insertAns, min(deleteAns, replaceAns))

    dp[i][j] = ans
    return dp[i][j]

def solveTab(word1, word2):
    n = len(word1)
    m = len(word2)
    # step 1: create dp array
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    
    # step 2: base case analysis and update
    for j in range(m):
        dp[n][j] = m - j
    
    for i in range(n):
        dp[i][m] = n - i

    # step 3: loop decide
    for i in range(n - 1, -1 , -1):
        for j in range(m - 1, -1, -1):
            ans = 0
            if word1[i] == word2[j]:    # match
                dp[i][j] = dp[i + 1][j + 1]
            else:
                insertAns = 1 + dp[i][j + 1]
                deleteAns = 1 + dp[i + 1][j]
                replaceAns  = 1 + dp[i + 1][j + 1]

                ans = min(insertAns, min(deleteAns, replaceAns))

                dp[i][j] = ans
    
    return dp[0][0]

def solveSo(word1, word2):
    n = len(word1)
    m = len(word2)
    # step 1: create dp array
    # dp = [[0] * (m + 1) for _ in range(n + 1)]

    curr = [0] * (m + 1)
    next = [0] * (m + 1)
    
    # step 2: base case analysis and update
    for j in range(m):
        next[j] = m - j
    
    # for i in range(n):
    #     dp[i][m] = n - i

    # step 3: loop decide
    for i in range(n - 1, -1 , -1):
        for j in range(m - 1, -1, -1):
            
            curr[m] = n - i

            ans = 0
            if word1[i] == word2[j]:    # match
                curr[j] = next[j + 1]
            else:
                insertAns = 1 + curr[j + 1]
                deleteAns = 1 + next[j]
                replaceAns  = 1 + next[j + 1]

                ans = min(insertAns, min(deleteAns, replaceAns))

                curr[j] = ans

        next = curr.copy()

    return next[0]

def editDistance(word1, word2):
    # return solve(word1, word2, 0, 0)
    n = len(word1)
    m = len(word2)

    # dp = [[-1] * m for _ in range(n)]
    # return solveMem(word1, word2, 0, 0, dp)

    # return solveTab(word1, word2)

    return solveSo(word1, word2)


# word1 = 'horse'
# word2 = 'ros'
word1 = 'harekrishna'
word2 = 'hareraama'
print(editDistance(word1, word2))