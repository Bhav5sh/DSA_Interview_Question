def solve(obstacles, curr_lane, pos):
    # base case
    if pos == len(obstacles) - 1:
        return 0
    
    ans = float('inf')

    if obstacles[pos + 1] != curr_lane: # no side ways jump
        ans = solve(obstacles, curr_lane, pos + 1)
    else:
        # do side ways jump
        for i in range(1, 4):
            if curr_lane != i and obstacles[pos] != i:
                ans = min(ans, 1 + solve(obstacles, i, pos))

    return ans        

def solveMem(obstacles, curr_lane, pos, dp):
    # base case
    if pos == len(obstacles) - 1:
        return 0
    
    if dp[curr_lane][pos] != -1:
        return dp[curr_lane][pos]
    
    ans = float('inf')

    if obstacles[pos + 1] != curr_lane:
        ans = solveMem(obstacles, curr_lane, pos + 1, dp)
    else:
        # do side ways jump
        for i in range(1, 4):
            if curr_lane != i and obstacles[pos] != i:
                ans = min(ans, 1 + solveMem(obstacles, i, pos, dp))

    dp[curr_lane][pos] = ans
    return dp[curr_lane][pos]


def solveTab(obstacles):
    n = len(obstacles)
    # step 1: create dp array
    dp = [[float('inf')] * n for _ in range(4)]

    # step 2: base case analysis an update
    dp[0][n - 1] = 0
    dp[1][n - 1] = 0
    dp[2][n - 1] = 0
    dp[3][n - 1] = 0

    # step 3: loop decide

    for curr_pos in range(n - 2, -1, -1):
        for curr_lane in range(1, 4):
            if obstacles[curr_pos + 1] != curr_lane:
                dp[curr_lane][curr_pos] = dp[curr_lane][curr_pos + 1]
            else:
                # do side ways jump
                ans = float('inf')
                for i in range(1, 4):
                    if curr_lane != i and obstacles[curr_pos] != i:
                        ans = min(ans, 1 + dp[i][curr_pos + 1])     #***

                dp[curr_lane][curr_pos] = ans
    
    return min(dp[2][0], min(1 + dp[1][0], 1 + dp[3][0]))

def solveSo(obstacles):
    n = len(obstacles)
    # step 1: create dp array
    # dp = [[float('inf')] * n for _ in range(4)]

    curr = [float('inf')] * 4
    next = [float('inf')] * 4

    # step 2: base case analysis an update
    next[0] = 0
    next[1] = 0
    next[2] = 0
    next[3] = 0

    # step 3: loop decide

    for curr_pos in range(n - 2, -1, -1):
        for curr_lane in range(1, 4):
            if obstacles[curr_pos + 1] != curr_lane:
                curr[curr_lane] = next[curr_lane]
            else:
                # do side ways jump
                ans = float('inf')
                for i in range(1, 4):
                    if curr_lane != i and obstacles[curr_pos] != i:
                        ans = min(ans, 1 + next[i])     #***

                curr[curr_lane] = ans

        next = curr
        
    return min(next[2], min(1 + next[1], 1 + next[3]))

def minimumSideWaysJump(obstacles):
    # return solve(obstacles, 2, 0)
    n = len(obstacles)

    # dp = [[-1] * n for _ in range(4)]
    # return solveMem(obstacles, 2, 0, dp)

    # return solveTab(obstacles)

    return solveSo(obstacles)

obstacles = [0,1,2,3,0,2,1,1]
# obstacles = [0,1,2,3,0]
print(minimumSideWaysJump(obstacles))