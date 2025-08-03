from collections import defaultdict

def dfs(node, parent, visited, adjlist):
    visited[node] = True

    for neighbor in adjlist[node]:
        if visited[neighbor] and parent != -1 and neighbor != parent:   # condition for cycle detection
            return True
        
        if not visited[neighbor]:
            if dfs(neighbor, node, visited, adjlist):
                return True
    
    return False

def cycleDetection(n, edges):
    adjlist = defaultdict(list)
    
    for u, v in edges:
        adjlist[u].append(v)
        adjlist[v].append(u)

    visited = [False] * (n + 1)
    for i in range(1, n + 1):
        if not visited[i]:
            if dfs(i, -1, visited, adjlist):
                return True
    
    return False

n = 9
edges = [[1,2],[2,3],[4,5],[5,6],[5,7],[6,8],[7,8],[8,9]]
n = 5
edges = [[1,2],[2,3],[4,5]]
print(cycleDetection(n, edges))

