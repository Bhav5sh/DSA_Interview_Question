from collections import defaultdict

def dfs(node, parent, timer, discovery, low, visited, adjlist, result):
    visited[node] = True
    discovery[node] = low[node] = timer
    timer += 1

    child = 0
    for neighbor in adjlist[node]:        
        if neighbor == parent:
            continue

        if not visited[neighbor]:
            child += 1
            dfs(neighbor, node, timer, discovery, low, visited, adjlist, result)
            low[node] = min(low[node], low[neighbor])

            # check node in articulation point

            # print(node, neighbor)
            if low[neighbor] >= discovery[node] and parent != -1:
                result.append(node)
            
            # check for parent node(root node) is A.P
            if parent == -1 and child > 1:
                # print('child', child)
                result.append(node)     
        else:
            # Back edge
            low[node] = min(low[node], discovery[neighbor])

def articulationPoint(n, edges):
    adjlist = defaultdict(list)
    for u, v in edges:
        adjlist[u].append(v)
        adjlist[v].append(u)
    
    # print(adjlist)

    timer = 0
    discovery = [-1] * n
    low = [-1] * n
    parent = -1
    visited = [False] * n
    
    result = []

    for i in range(n):
        if not visited[i]:
            # print(i)
            dfs(i, parent, timer, discovery, low, visited, adjlist, result)

    return result

n = 5
edges = [[0,1],[0,3],[0,4],[1,2],[3,4]]
print(articulationPoint(n, edges))