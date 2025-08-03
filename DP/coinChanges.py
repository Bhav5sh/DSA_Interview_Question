def solve(coins, amount):
    # base case
    if amount < 0:
        return float('inf')
    
    if amount == 0:
        return 0
    
    ans = float('inf')
    for coin in coins:
        ans = min(ans, 1 + solve(coins, amount - coin))
    
    return ans

def solveMem(coins, amount, dp):
    # base case
    if amount < 0:
        return float('inf')
    
    if amount == 0:
        return 0
    
    if dp[amount] != -1:
        return dp[amount]

    ans = float('inf')
    for coin in coins:
        ans = min(ans, 1 + solveMem(coins, amount - coin, dp))
    
    dp[amount] = ans
    return dp[amount]
    
def solveTab(coins, amount):
    # step 1: crete dp array
    dp = [float('inf')] * (amount + 1)

    # step 2: based case analysis and update
    dp[0] = 0

    for i in range(1, amount + 1):
        ans = float('inf')
        for coin in coins:
            if i - coin >= 0:
                ans = min(ans, 1 + dp[i - coin])
        
        dp[i] = ans

    return dp[amount]  

def coin_Changes(coins, amount):
    # res = solve(coins, amount)  
    # return -1 if res == float('inf') else res

    # dp = [-1] * (amount + 1)
    # res = solveMem(coins, amount, dp)
    # return -1 if res == float('inf') else res

    res = solveTab(coins, amount)
    return -1 if res == float('inf') else res

coins = [1,2,5]
amount = 25
print(coin_Changes(coins, amount))