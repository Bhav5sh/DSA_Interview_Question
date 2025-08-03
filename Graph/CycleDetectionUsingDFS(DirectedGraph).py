from collections import defaultdict

def dfs(node, visited, dfsVisited, adjlist):
    visited[node] = True
    dfsVisited[node] = True

    for neighbor in adjlist[node]:
        if visited[neighbor] and dfsVisited[neighbor]:  # cycle present condition
            return True

        if not visited[neighbor]:
            if dfs(neighbor, visited, dfsVisited, adjlist):
                return True
    
    dfsVisited[node] = False
    return False

def cycleDetection(n , edges):
    adjlist = defaultdict(list)
    for u, v in edges:
        adjlist[u].append(v)

    visited = [False] * (n + 1)
    dfsVisited = [False] * (n + 1) 

    for i in range(1, n + 1):
        if not visited[i]:
            ans = dfs(i, visited, dfsVisited, adjlist)
            if ans:
                return True
            
    return False

n = 8
edges = [[1,2],[2,3],[2,4],[3,7],[3,4],[4,5],[5,6],[8,7]]
print(cycleDetection(n , edges))