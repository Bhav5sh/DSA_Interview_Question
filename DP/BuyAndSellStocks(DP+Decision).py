def buyAndSellStocks(prices):
    mini = prices[0]
    profit = 0

    for i in range(1, len(prices)):
        diff = prices[i] - mini
        profit = max(profit, diff)
        mini = min(mini, prices[i])

    return profit

prices = [7,1,5,3,6,4]
print(buyAndSellStocks(prices))