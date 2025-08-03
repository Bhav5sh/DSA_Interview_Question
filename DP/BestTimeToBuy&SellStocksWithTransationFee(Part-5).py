def solve(index, buy, prices, transactionFee):
    # base case
    if index == len(prices):
        return 0
    
    profit = 0

    if buy:
        buykaro = -prices[index] + solve(index + 1, 0, prices, transactionFee)
        skipkaro = 0 + solve(index + 1, 1, prices, transactionFee)
        profit = max(buykaro, skipkaro)
    else:
        sellKaro = prices[index] - transactionFee + solve(index + 1, 1, prices, transactionFee)
        skipkaro = 0 + solve(index + 1, 0, prices, transactionFee)
        profit = max(sellKaro, skipkaro)

    return profit

def solveMem(index, buy, prices, transactionFee, dp):
    # base case
    if index == len(prices):
        return 0
    
    if dp[index][buy] != -1:
        return dp[index][buy]
    
    profit = 0

    if buy:
        buykaro = -prices[index] + solveMem(index + 1, 0, prices, transactionFee, dp)
        skipkaro = 0 + solveMem(index + 1, 1, prices, transactionFee, dp)
        profit = max(buykaro, skipkaro)
    else:
        sellKaro = prices[index] - transactionFee + solveMem(index + 1, 1, prices, transactionFee, dp)
        skipkaro = 0 + solveMem(index + 1, 0, prices, transactionFee, dp)
        profit = max(sellKaro, skipkaro)

    dp[index][buy] = profit
    return dp[index][buy]

def solveTab(prices, transactionFee):
    n = len(prices)
    # step 1: create dp array
    dp = [[0] * 2 for _ in range(n + 1)]

    # step 2: base case analysis and update

    # step 3: loop decide
    for index in range(n - 1, -1, -1):
        for buy in range(0, 2):
            profit = 0

            if buy:
                buykaro = -prices[index] + dp[index + 1][0]
                skipkaro = 0 + dp[index + 1][1]
                profit = max(buykaro, skipkaro)
            else:
                sellKaro = prices[index] - transactionFee + dp[index + 1][1]
                skipkaro = 0 + dp[index + 1][0]
                profit = max(sellKaro, skipkaro)

            dp[index][buy] = profit

    return dp[0][1]

def solveSo(prices, transactionFee):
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
                buykaro = -prices[index] + next[0]
                skipkaro = 0 + next[1]
                profit = max(buykaro, skipkaro)
            else:
                sellKaro = prices[index] - transactionFee + next[1]
                skipkaro = 0 + next[0]
                profit = max(sellKaro, skipkaro)

            curr[buy] = profit

        next = curr.copy()

    return next[1]

def bestTimeToBuyAndSellStocks(prices, fee):
    # return solve(0, 1, prices, fee)

    n = len(prices)
    # dp = [[-1] * 2 for _ in range(n)]
    # return solveMem(0, 1, prices, fee, dp)

    # return solveTab(prices, fee)

    return solveSo(prices, fee)

prices = [1,3,2,8,4,9]
fee = 2
prices = [3,2,6,5,0,3,9,3,5,21,3]
fee = 3
print(bestTimeToBuyAndSellStocks(prices, fee))