# 286. Walls and Gates (LeetCode)
# You are given a m x n 2D grid initialized with these three possible values.

# 1. -1 - A wall or an obstacle.
# 2. 0 - A gate.
# 3.  INF - Infinity means an empty room. We use the value 231 - 1 = 2147483647 to represent INF as you may assume that the distance to a gate is less than 2147483647.
#     Fill each empty room with the distance to its nearest gate. If it is impossible to reach a gate, it should be filled with INF.


from collections import deque

INF = float('inf')
grid =[[INF, -1, 0, INF],[INF, INF, INF, -1],[INF, -1, INF, -1],[0, -1, INF, INF]]

q = deque()
m = len(grid)
n = len(grid[0])

for i in range(m):
    for j in range(n):
      if grid[i][j] == 0:
        q.append((i, j, 0))

visited = set()

while q:
  for _ in range(len(q)):
    r, c, d = q.popleft()

    for dr, dc in [[1, 0], [0, 1], [-1, 0], [0, -1]]:
      nr = dr + r
      nc = dc + c
      if 0 <= nr < m and 0 <= nc < n and (nr, nc) not in visited and grid[nr][nc] == INF:
        visited.add((nr, nc))
        grid[nr][nc] = d + 1
        q.append((nr, nc, d + 1))

print('filled grid with nearest distance')
for row in grid:
  print(row)