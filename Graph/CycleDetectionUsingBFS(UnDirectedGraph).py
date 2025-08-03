from collections import defaultdict, deque

def bfs(node, visited, adjlist, parent):
    q = deque()
    q.append(node)
    visited[node] = True

    while q:
        frontNode = q.popleft()

        for neighbor in adjlist[frontNode]:
            if visited[neighbor] and parent[frontNode] != -1 and parent[frontNode] != neighbor:  # cycle present condition
                return True
            
            if not visited[neighbor]:
                q.append(neighbor)
                visited[neighbor] = True
                parent[neighbor] = frontNode

    return False
    

def cycleDetection(n, edges):
    adflist = defaultdict(list)
    for u, v in edges:
        adflist[u].append(v)
        adflist[v].append(u)
    
    visited = [False] * (n + 1)
    parent = [-1] * (n + 1)

    for i in range(1, n + 1):
        if not visited[i]:
            if bfs(i, visited, adflist, parent):
                return True
    
    # print('parent', parent)
    return False

n = 9
edges = [[1,2],[2,3],[4,5],[5,6],[5,7],[6,8],[7,8],[8,9]]
# n = 5
# edges = [[1,2],[2,3],[4,5]]
print(cycleDetection(n, edges))