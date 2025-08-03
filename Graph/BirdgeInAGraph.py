from collections import defaultdict 

def dfs(node, parent, timer, discovery, low, visited, adjlist, result):
    visited[node] = True
    discovery[node] = low[node] = timer
    timer += 1

    for neighbor in adjlist[node]:
        if neighbor == parent:
            continue

        if not visited[neighbor]:
            dfs(neighbor, node, timer, discovery, low, visited, adjlist, result)
            low[node] = min(low[node], low[neighbor])

            # check edge is bridge
            if low[neighbor] > discovery[node]:
                ans = []
                ans.append(node)
                ans.append(neighbor)
                result.append(ans)
        else:
            # Back edges
            low[node] = min(low[node], discovery[neighbor])


def bridgeInGraph(n, edges):
    adjlist = defaultdict(list)
    for u, v in edges:
        adjlist[u].append(v)
        adjlist[v].append(u)
    
    timer = 0
    discovery = [-1] * n
    low = [-1] * n
    parent = -1
    visited = [False] * n

    result = []

    for i in range(n):
        if not visited[i]:
            dfs(i, parent, timer, discovery, low, visited, adjlist, result)

    return result

n = 5
edges = [[0,1],[0,3],[0,2],[1,2],[3,4]]
print(bridgeInGraph(n, edges))
