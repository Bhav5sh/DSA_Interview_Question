# Transation operation number

def solve(index, opNo, k, prices):
    # base case
    if index == len(prices):
        return 0
    
    if opNo == 2 * k:
        return 0
    
    profit = 0

    if opNo % 2 == 0: # buy allowed
        buyKaro = -prices[index] + solve(index + 1, opNo + 1, k, prices)
        skipKaro = 0 + solve(index + 1, opNo, k, prices) 
        profit = max(buyKaro, skipKaro)
    else:   
        sellKaro = prices[index] + solve(index + 1, opNo + 1, k, prices)
        skipKaro = 0 + solve(index + 1, opNo, k, prices)
        profit = max(sellKaro, skipKaro)
    
    return profit

def solveMem(index, opNo, k, prices, dp):
    # base case
    if index == len(prices):
        return 0
    
    if opNo == 2 * k:
        return 0
    
    if dp[index][opNo] != -1:
        return dp[index][opNo]
    
    profit = 0

    if opNo % 2 == 0: # buy allowed
        buyKaro = -prices[index] + solveMem(index + 1, opNo + 1, k, prices, dp)
        skipKaro = 0 + solveMem(index + 1, opNo, k, prices, dp) 
        profit = max(buyKaro, skipKaro)
    else:   
        sellKaro = prices[index] + solveMem(index + 1, opNo + 1, k, prices, dp)
        skipKaro = 0 + solveMem(index + 1, opNo, k, prices, dp)
        profit = max(sellKaro, skipKaro)
    
    dp[index][opNo] = profit
    return dp[index][opNo]

def solveTab(prices):
    n = len(prices)
    # step 1: create dp array 
    dp = [[0] * (2*k + 1) for _ in range(n + 1)]

    # step 2: base case analyssi and update

    # step 3: loop decide 
    for index in range(n - 1, -1, -1):
        for opNo in range(2*k):
            profit = 0

            if opNo % 2 == 0: # buy allowed
                buyKaro = -prices[index] + dp[index + 1][opNo + 1]
                skipKaro = 0 + dp[index + 1][opNo] 
                profit = max(buyKaro, skipKaro)
            else:   
                sellKaro = prices[index] + dp[index + 1][opNo + 1]
                skipKaro = 0 + dp[index + 1][opNo]
                profit = max(sellKaro, skipKaro)
            
            dp[index][opNo] = profit
    
    return dp[0][0]

def solveSo(prices):
    n = len(prices)
    # step 1: create dp array 
    # dp = [[0] * (2*k + 1) for _ in range(n + 1)]

    curr = [0] * (2*k + 1)
    next = [0] * (2*k + 1)

    # step 2: base case analyssi and update

    # step 3: loop decide 
    for index in range(n - 1, -1, -1):
        for opNo in range(2*k):
            profit = 0

            if opNo % 2 == 0: # buy allowed
                buyKaro = -prices[index] + next[opNo + 1]
                skipKaro = 0 + next[opNo] 
                profit = max(buyKaro, skipKaro)
            else:   
                sellKaro = prices[index] + next[opNo + 1]
                skipKaro = 0 + next[opNo]
                profit = max(sellKaro, skipKaro)
            
            curr[opNo] = profit

        next = curr.copy()
    
    return next[0]

def bestTimeToBuyAndSellStocks(prices, k):
    # return solve(0, 0, k, prices)

    n = len(prices)
    # dp = [[-1] * (2*k) for _ in range(n)]
    # return solveMem(0, 0, k, prices, dp)

    # return solveTab(prices)

    return solveSo(prices)

prices = [3,2,6,5,0,3,9,3,5,21,3]
k = 3
# prices = [3,2,6,5,0,3]
# k = 2
print(bestTimeToBuyAndSellStocks(prices, k))