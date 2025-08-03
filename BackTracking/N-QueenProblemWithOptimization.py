def isSafe(row, col, board, map_For_sameRow, map_For_sameLowerDiagonal, map_For_sameUpperDiagonal):

    # for same row
    if map_For_sameRow.get(row, False) == True:
        return False
    
    # for same diagonal

    # lower diagonal
    if map_For_sameLowerDiagonal.get(row + col, False) == True:
        return False
    
    # upper diagonal
    if map_For_sameUpperDiagonal.get(n - 1 + col - row, False) == True:
        return False
    
    return True

def printSolution(board, ans, n):
    temp = []
    for i in range(n):
        for j in range(n):
            temp.append(board[i][j])
    
    ans.append(temp)

def NQueen(n, board, col, ans, map_For_sameRow, map_For_sameLowerDiagonal, map_For_sameUpperDiagonal):
    # base case
    if col >= n:
        printSolution(board, ans, n)
        return
    
    # traverse whole row for particular col and is safe to palce
    for row in range(n):
        if isSafe(row, col, board, map_For_sameRow, map_For_sameLowerDiagonal, map_For_sameUpperDiagonal):
            print('row col', row, col)
            board[row][col] = 1
            map_For_sameRow[row] = True
            map_For_sameLowerDiagonal[row + col] = True
            map_For_sameUpperDiagonal[n - 1 + col - row] = True
            # recursive call
            NQueen(n, board, col + 1, ans, map_For_sameRow, map_For_sameLowerDiagonal, map_For_sameUpperDiagonal)
            # backtrack
            board[row][col] = 0
            del map_For_sameRow[row]
            del map_For_sameLowerDiagonal[row + col]
            del map_For_sameUpperDiagonal[n - 1 + col - row]
n = 4
board = [[0]*n for _ in range(n)]
ans = []
map_For_sameRow = {}
map_For_sameLowerDiagonal = {}
map_For_sameUpperDiagonal = {} 
NQueen(n, board, 0, ans, map_For_sameRow, map_For_sameLowerDiagonal, map_For_sameUpperDiagonal)
print(f'all possible way to place {n} queens in chees board', ans)