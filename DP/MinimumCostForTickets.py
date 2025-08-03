from collections import deque 

def solve(Days, cost, index):
    n = len(Days)
    # base case
    if index >= n:
        return 0
    
    # 1 day pass
    option1 = cost[0] + solve(Days, cost, index + 1)

    # 7 day pass
    i = index
    while i < n and Days[i] < Days[index] + 7:
        i += 1
    
    option2 = cost[1] + solve(Days, cost, i)

    # 30 day pass
    i = index
    while i < n and Days[i] < Days[index] + 30:
        i += 1
        
    option3 = cost[2] + solve(Days, cost, i)

    return min(option1, min(option2, option3))

def solveMem(Days, cost, index, dp):
    n = len(Days)
    # base case
    if index >= n:
        return 0
    
    if dp[index] != -1:
        return dp[index]

    # 1 day pass
    option1 = cost[0] + solveMem(Days, cost, index + 1, dp)

    # 7 day pass
    i = index
    while i < n and Days[i] < Days[index] + 7:
        i += 1
    
    option2 = cost[1] + solveMem(Days, cost, i, dp)

    # 30 day pass
    i = index
    while i < n and Days[i] < Days[index] + 30:
        i += 1
        
    option3 = cost[2] + solveMem(Days, cost, i, dp)

    dp[index] = min(option1, min(option2, option3))
    return dp[index]

def solveTab(Days, cost):
    n = len(Days)
    # step 1: create dp array
    dp = [float('inf')] * (n + 1)

    # step 2: base case analysis and update
    dp[n] = 0

    # step 3: loop decide
    for k in range(n - 1, -1, -1):
        # 1 day pass
        option1 = cost[0] + dp[k + 1]

        # 7 day pass
        i = k
        while i < n and Days[i] < Days[k] + 7:
            i += 1
        
        option2 = cost[1] + dp[i]

        # 30 day pass
        i = k
        while i < n and Days[i] < Days[k] + 30:
            i += 1
            
        option3 = cost[2] + dp[i]

        dp[k] = min(option1, min(option2, option3))

    return dp[0]

def solveSo(Days, cost):
    monthly = deque()     # at max 30 entries
    weekly = deque()      # at max 7 entries
    ans = 0

    for day in Days:
        # step 1: remove expaired days from queue
        while len(monthly) != 0 and monthly[0][0] + 30 <= day:
            monthly.popleft()

        while len(weekly) != 0 and weekly[0][0] + 7 <= day:
            weekly.popleft()
        
        # step 2: push current day cost
        weekly.append((day, ans + cost[1]))
        monthly.append((day, ans + cost[2]))

        # step 3: ans update
        ans = min(ans + cost[0], min(weekly[0][1], monthly[0][1]))
    
    return ans

def miniCostForTickets(Days, cost):
    n = len(Days)
    # return solve(Days, cost, 0)

    # dp = [-1] * (n + 1)
    # return solveMem(Days, cost, 0, dp)

    # return solveTab(Days, cost)
    
    return solveSo(Days, cost)      # T>C --> O(N) S.C --> O(1)

Days = [2,5]
# Days = [1,4,6,7,8,20]
cost = [1,4,25]
# cost = [2,7,15]
print(miniCostForTickets(Days, cost))