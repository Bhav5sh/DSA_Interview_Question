from collections import defaultdict

def dfs(node, visited, stack, adjlist):
    visited[node] = True

    for neighbor, w in adjlist[node]:
        if not visited[neighbor]:
            dfs(neighbor, visited, stack, adjlist)
    
    stack.append(node)

def shortestPath(src, n, edges):
    adjlist = defaultdict(list)
    for u, v, w in edges:
        adjlist[u].append([v, w])
    
    # step 1: topological sort ordering 
    visited = [False] * n
    stack = []
    for i in range(n):
        if not visited[i]:
            dfs(i, visited, stack, adjlist)

    # step 2: update distannce array
    dist = [float('inf')] * n
    dist[src] = 0

    while stack:
        top = stack.pop()
        if dist[top] != float('inf'):
            for neighbor, weight in adjlist[top]:
                if dist[top] + weight < dist[neighbor]:
                    dist[neighbor] = dist[top] + weight
    
    return dist


src = 1
n = 6
edges = [[0,1,5],[0,2,3],[1,2,2],[1,3,6],[2,3,7],[2,4,4],[2,5,2],[3,4,-1],[4,5,-2]]
print(shortestPath(src, n, edges))