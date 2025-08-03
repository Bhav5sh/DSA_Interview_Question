def isSafe(row, col, board):
    x = row
    y = col
    # for same row
    while y >= 0:
        if board[x][y] == 1:
            return False
        y -= 1
    
    # for same diagonal

    # upper diagonal
    x = row
    y = col
    while x >= 0 and y >= 0:
        if board[x][y] == 1:
            return False
        x -= 1
        y -= 1
    
    # lower diagonal
    x = row
    y = col
    while x < n and y >= 0:
        if board[x][y] == 1:
            return False
        
        x += 1
        y -= 1
    
    return True

def printSolution(board, ans, n):
    temp = []
    for i in range(n):
        for j in range(n):
            temp.append(board[i][j])
    
    ans.append(temp)

def NQueen(n, board, col, ans):
    # base case
    if col >= n:
        printSolution(board, ans, n)
        return
    
    # tarverse whole row for particular column and check is safe to place
    for row in range(n):
        if isSafe(row, col, board):
            board[row][col] = 1
            # recursive call
            NQueen(n, board, col + 1, ans)
            # backtrack
            board[row][col] = 0

n = 4
board = [[0]*n for _ in range(n)]
ans = []
NQueen(n, board, 0, ans)

print(f'all possible way to place {n} queens in chees board', ans)
# T.C --> O(N!)
# S.C --> O( N * N)