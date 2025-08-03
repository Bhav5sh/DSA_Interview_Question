def solve(row, col, board, path, ans, visited):
    # base case
    if row == len(board) - 1 and col == len(board) - 1:
        ans.append(path)
        return 
    
    visited[row][col] = True
    directions = [(1, 0, 'D'), (0, -1, 'L'), (0, 1, 'R'), (-1, 0, 'U')]
    for x, y, dir in directions:
        newX = row + x
        newY = col + y
        if newX >= 0 and newX < len(board) and newY >= 0 and newY < len(board) and board[newX][newY] == 1 and not visited[newX][newY]:
            path += dir
            solve(newX, newY, board, path, ans, visited)
            # Backtrack
            path = path[:-1]

    # Backtrack
    visited[row][col] = False


board = [[1,1,0,0],[1,1,0,0],[1,1,1,1],[0,1,1,1]]
n = len(board)
visited = [[False]*n for _ in range(n)]
ans = []
path = ''
if board[0][0] == 0:
    print("we can't reach destination", [])
else:
    solve(0, 0, board, path, ans, visited)
    print('all possible directions to reach destination', ans)