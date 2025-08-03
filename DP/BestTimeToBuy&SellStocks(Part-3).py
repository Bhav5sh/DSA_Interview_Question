def solve(index, buy, prices, limit):
    # base case
    if index == len(prices):
        return 0
    
    if limit == 0:
        return 0
    
    profit = 0

    if buy:
        buyKaro = -prices[index] + solve(index + 1, 0, prices, limit)
        skipKaro = 0 + solve(index + 1, 1, prices, limit)
        profit = max(buyKaro, skipKaro)
    else:
        sellKaro = prices[index] + solve(index + 1, 1, prices, limit - 1)
        skipKaro = 0 + solve(index + 1, 0, prices, limit)
        profit = max(sellKaro, skipKaro)

    return profit

def solveMem(index, buy, prices, limit, dp):
    # base case
    if index == len(prices):
        return 0
    
    if limit == 0:
        return 0
        
    if dp[index][buy][limit] != -1:
        return dp[index][buy][limit]
    
    profit = 0

    if buy:
        buyKaro = -prices[index] + solveMem(index + 1, 0, prices, limit, dp)
        skipKaro = 0 + solveMem(index + 1, 1, prices, limit, dp)
        profit = max(buyKaro, skipKaro)
    else:
        sellKaro = prices[index] + solveMem(index + 1, 1, prices, limit - 1, dp)
        skipKaro = 0 + solveMem(index + 1, 0, prices, limit, dp)
        profit = max(sellKaro, skipKaro)

    dp[index][buy][limit] = profit
    return dp[index][buy][limit]

def solveTab(prices):
    n = len(prices)
    # step 1: create dp array
    dp = [[[0] * 3 for _ in range(2)] for _ in range(n + 1)]

    # step 2: base case analysis and update

    # step 3: loop decide
    for index in range(n - 1, -1 , -1):
        for buy in range(0, 2):
            for limit in range(1, 3):
                profit = 0

                if buy:
                    buyKaro = -prices[index] + dp[index + 1][0][limit]
                    skipKaro = 0 + dp[index + 1][1][limit]
                    profit = max(buyKaro, skipKaro)
                else:
                    sellKaro = prices[index] + dp[index + 1][1][limit - 1]
                    skipKaro = 0 + dp[index + 1][0][limit]
                    profit = max(sellKaro, skipKaro)

                dp[index][buy][limit] = profit

    return dp[0][1][2]

def solveSo(prices):
    n = len(prices)
    # step 1: create dp array
    # dp = [[[0] * 3 for _ in range(2)] for _ in range(n + 1)]

    curr = [[0] * 3 for _ in range(2)]
    next = [[0] * 3 for _ in range(2)]

    # step 2: base case analysis and update

    # step 3: loop decide
    for index in range(n - 1, -1 , -1):
        for buy in range(0, 2):
            for limit in range(1, 3):
                profit = 0

                if buy:
                    buyKaro = -prices[index] + next[0][limit]
                    skipKaro = 0 + next[1][limit]
                    profit = max(buyKaro, skipKaro)
                else:
                    sellKaro = prices[index] + next[1][limit - 1]
                    skipKaro = 0 + next[0][limit]
                    profit = max(sellKaro, skipKaro)

                curr[buy][limit] = profit

        next = curr.copy()
    
    return next[1][2]

def bestTimeToBuyAndSellStocks(prices):
    # return solve(0, 1, prices, 2)

    n = len(prices)
    # dp = [[[-1] * 3 for _ in range(2)] for _ in range(n)]
    # return solveMem(0, 1, prices, 2, dp)

    # return solveTab(prices)

    return solveSo(prices)

prices = [7,1,5,3,6,4]
print(bestTimeToBuyAndSellStocks(prices))