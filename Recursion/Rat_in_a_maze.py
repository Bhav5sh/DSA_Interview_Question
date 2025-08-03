def solve(m, n, x, y, visited, path, ans):
    # base case 
    if x == m-1 and y ==  n-1:
        ans.append(path)
    visited[x][y] = True
    direction = [("D", 1, 0),("L", 0, -1),("R", 0, 1),("U", -1, 0)]

    for dir, x_chng, y_chng in direction:
        newx = x + x_chng
        newy = y + y_chng
        if newx>=0 and newx<m and newy>=0 and newy<n and matrix[newx][newy]==1 and not visited[newx][newy]:
            path += dir
            solve(m, n, newx, newy, visited, path, ans)
            # backtrack
            path = path[:-1]

    visited[x][y] = False



matrix = [[1,0,0,0],[1,1,0,0],[1,1,0,1],[0,1,1,1]]
m = len(matrix)
n = len(matrix[0])
srcx = 0
srcy = 0
visited = [[False]*n for _ in range(m)]
ans = []
path = ''
if matrix[srcx][srcy] == 0:
    # return ans
    print(ans)

solve(m, n, srcx, srcy, visited, path, ans)

print(ans)