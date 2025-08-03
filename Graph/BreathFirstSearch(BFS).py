from collections import defaultdict, deque


def bfs(node, visited, adjList, ans):

    q = deque()
    q.append(node)
    visited[node] = True
    res = []

    while q:
        frontNode = q.popleft()
        res.append(frontNode)

        for neighbor in adjList[frontNode]:
            if not visited[neighbor]:
                q.append(neighbor)
                visited[neighbor] = True 
    
    ans.append(res)

n = 5
edges = [[0,3],[3,1],[1,2],[1,4]]

# graph creation
adjList = defaultdict(list)
# fill with edges
for u, v in edges:
    adjList[u].append(v)
    adjList[v].append(u)

print(adjList)
ans = []
visited = [False] * n

for i in range(n):
    if not visited[i]:
        bfs(i, visited, adjList, ans)

print(f'bfs traversal of disconnected graph, {ans}')