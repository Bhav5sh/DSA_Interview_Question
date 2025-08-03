from collections import defaultdict

def dfs(node, visited, adjlist, ans):

    visited[node] = True
    ans.append(node)

    for neighbor in adjlist[node]:
        if not visited[neighbor]:
            dfs(neighbor, visited, adjlist, ans)
    

n  = 8
edges = [[0,2],[2,1],[1,3],[3,4],[4,2],[5,6],[6,7],[7,5]]
adjlist = defaultdict(list)
for u, v in edges:
    adjlist[u].append(v)
    adjlist[v].append(u)

visited = [False] * n
res = []
for i in range(n):
    if not visited[i]:
        ans = []
        dfs(i, visited, adjlist, ans)
        res.append(ans)

print(f'dfs traversal of disconnected graph {res}')
