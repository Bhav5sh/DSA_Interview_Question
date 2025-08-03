from collections import defaultdict


def dfs(node, visited, adjlist):
    visited[node] = True

    for neighbor in adjlist[node]:
        if not visited[neighbor]:
            dfs(neighbor, visited, adjlist)

def NumberOfConnectComponent(n, edges):
    adjlist = defaultdict(list)
    for u, v in edges:
        adjlist[u].append(v)
        adjlist[v].append(u)
    
    CountOfconnectComponent = 0
    visited = [False] * n

    for i in range(n):
        if not visited[i]:
            CountOfconnectComponent += 1
            dfs(i, visited, adjlist)
    
    return CountOfconnectComponent


n = 5
# edges = [[0, 1], [1, 2], [2, 3], [3, 4]]
edges = [[0, 1], [1, 2], [3, 4]]
print(NumberOfConnectComponent(n, edges))