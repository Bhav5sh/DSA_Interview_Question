def solve(items, index, w):
    # base case
    if index == 0:
        if items[0][0] <= w:
            return items[0][1]
        else:
            return 0
        
    incl = 0
    if items[index][0] <= w:
        incl = items[index][1] + solve(items, index - 1, w - items[index][0])
    
    excl = 0 + solve(items, index - 1, w)

    return max(incl, excl)

def solveMem(items, index, w, dp):
    # base case
    if index == 0:
        if items[0][0] <= w:
            return items[0][1]
        else:
            return 0
    
    if dp[index][w] != -1:
        return dp[index][w]
        
    incl = 0
    if items[index][0] <= w:
        incl = items[index][1] + solveMem(items, index - 1, w - items[index][0], dp)
    
    excl = 0 + solveMem(items, index - 1, w, dp)

    dp[index][w] = max(incl, excl)
    return dp[index][w]

def solveTab(items, capacity):
    n = len(items)
    # step 1: create dp array
    dp = [[0] * (capacity + 1) for _ in range(n)]

    # step 2: base case analysis and update
    for w in range(capacity + 1):
        if items[0][0] <= w:
            dp[0][w] = items[0][1]
        else:
            dp[0][w] = 0
    
    # step 3: loop decide
    for index in range(1, n):
        for w in range(capacity + 1):
            incl = 0
            if items[index][0] <= w:
                incl = items[index][1] + dp[index - 1][w - items[index][0]]

            excl = 0 + dp[index - 1][w]

            dp[index][w] = max(incl, excl)

    return dp[n - 1][capacity]

def solveSo(items, capacity):
    n = len(items)
    curr = [0] * (capacity + 1)
    prev = [0] * (capacity + 1)

    # step 2: base case analysis and update
    for w in range(capacity + 1):
        if items[0][0] <= w:
            prev[w] = items[0][1]
        else:
            prev[w] = 0
    
    # step 3: loop decide
    for index in range(1, n):
        for w in range(capacity + 1):
            incl = 0
            if items[index][0] <= w:
                incl = items[index][1] + prev[w - items[index][0]]

            excl = 0 + prev[w]

            curr[w] = max(incl, excl)
        
        prev = curr

    return prev[capacity]

def solveMoreSo(items, capacity):       # T.C -- > O(N * capacity) S.C --> O(Capacity)
    n = len(items)
    curr = [0] * (capacity + 1)
    # prev = [0] * (capacity + 1)

    # step 2: base case analysis and update
    for w in range(capacity + 1):
        if items[0][0] <= w:
            curr[w] = items[0][1]
        else:
            curr[w] = 0
    
    # step 3: loop decide
    for index in range(1, n):
        for w in range(capacity, -1 , -1):
            incl = 0
            if items[index][0] <= w:
                incl = items[index][1] + curr[w - items[index][0]] # curr[w - items[index][0]] -- > it gives value of prev row and col <= w 

            excl = 0 + curr[w]      # curr[w] --> it gives value of prev row and same col 

            curr[w] = max(incl, excl)  # curr[w] -- > it update with vale of curr row and same col

    return curr[capacity]

def KnapSack_Problem(items, w):
    n = len(items)
    # return solve(items, n - 1, w)

    # dp = [[-1] * (w + 1) for _ in range(n)]
    # return solveMem(items, n - 1, w, dp )

    # return solveTab(items, w)

    # return solveSo(items, w)

    return solveMoreSo(items, w)

items = [(1,5),(2,4),(4,8),(5,6)]
w = 5

# print(10 - items[0][0])
print(KnapSack_Problem(items, w))