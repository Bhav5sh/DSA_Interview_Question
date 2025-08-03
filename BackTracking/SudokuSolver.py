def isSafe(row, col, board, val):
    for i in range(9):
        # same row
        if board[row][i] == val:
            return False
        
        # same col
        if board[i][col] == val:
            return False
        
        # check in 3 X 3 matrix
        if board[3 * (row // 3) + i // 3][3 * (col // 3) + i % 3] == val:
            return False
        
    return True

def sudokuSolver(board, n):

    for row in range(n):
        for col in range(n):
            if board[row][col] == 0:
                isRightval = False
                for val in range(9):
                    if isSafe(row, col, board, val):
                        isRightval = True
                        board[row][col] = val
                        # recursive call
                        sudokuSolver(board, n)
                        # backtrack
                        board[row][col] = 0
                
                if isRightval == False:
                    return False

    return True

n = 9
board = [[3,0,6,5,7,8,0,9,2],[5,2,9,1,3,4,7,6,8],[4,8,0,6,2,9,5,3,1],
        [2,6,3,4,1,5,9,8,7],[9,7,4,8,6,3,1,2,5],[8,5,1,7,9,2,6,4,3],
        [1,3,8,9,4,7,2,5,6],[6,9,2,3,5,0,8,7,4],[7,4,5,2,8,6,3,1,9]]

if sudokuSolver(board, n):
    print('yes solution is possible of this sudoku')
else:
    print('solution is not possible')

# T.C --> O(9^m)    m is number of emoty cells
# S.C --> O(1)  recursive stack only 9*9 = 81, so it is constant
