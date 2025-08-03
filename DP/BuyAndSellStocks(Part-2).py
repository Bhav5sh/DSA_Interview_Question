def solve(index, buy, prices):
    # base case
    if index == len(prices):
        return 0
    
    profit = 0

    if buy: # allowed for buy
        profit = max(-prices[index] + solve(index + 1, 0, prices), 0 + solve(index + 1, 1, prices))
    else:   # not allowed for buy
        profit = max(prices[index] + solve(index + 1, 1, prices), 0 + solve(index + 1, 0, prices))
    
    return profit

def solveMem(index, buy, prices, dp):
    # base case
    if index == len(prices):
        return 0
    
    if dp[index][buy] != -1:
        return dp[index][buy]
    
    profit = 0

    if buy: # allowed for buy
        profit = max(-prices[index] + solveMem(index + 1, 0, prices, dp), 0 + solveMem(index + 1, 1, prices, dp))
    else:   # not allowed for buy
        profit = max(prices[index] + solveMem(index + 1, 1, prices, dp), 0 + solveMem(index + 1, 0, prices, dp))
    
    dp[index][buy] = profit
    return dp[index][buy]

def solveTab(prices):
    n = len(prices)
    # step 1: create dp array
    dp = [[0] * 2 for _ in range(n + 1)]

    # step 2: base case analysis and update

    # step 3: loop decide
    for index in range(n - 1, -1, -1):
        for buy in range(0, 2):
            profit = 0
            if buy: 
                buyKaro = -prices[index] + dp[index + 1][0]
                skipKaro = 0 + dp[index + 1][1]
                profit = max(buyKaro, skipKaro) 
            else:   
                sellKaro = prices[index] + dp[index + 1][1]
                skipKaro = 0 + dp[index + 1][0]
                profit = max(sellKaro, skipKaro)
        
            dp[index][buy] = profit
    
    return dp[0][1]

def solveSo(prices):
    n = len(prices)
    # step 1: create dp array
    # dp = [[0] * 2 for _ in range(n + 1)]

    curr = [0] * 2
    next = [0] * 2

    # step 2: base case analysis and update

    # step 3: loop decide
    for index in range(n - 1, -1, -1):
        for buy in range(0, 2):
            profit = 0
            if buy: 
                buyKaro = -prices[index] + next[0]
                skipKaro = 0 + next[1]
                profit = max(buyKaro, skipKaro) 
            else:   
                sellKaro = prices[index] + next[1]
                skipKaro = 0 + next[0]
                profit = max(sellKaro, skipKaro)
        
            curr[buy] = profit

        next = curr.copy() 
    
    return next[1]

def buyAndSellStocks(prices):
    n = len(prices)
    # return solve(0, 1, prices)

    # dp = [[-1] * 2 for _ in range(n)]
    # return solveMem(0, 1, prices, dp)

    # return solveTab(prices)

    return solveSo(prices)
    
prices = [7,1,6,3,9,4]
print(buyAndSellStocks(prices))