from collections import defaultdict

def dfs(node, visited, stack, adjlist):
    visited[node] = True

    for neighbor in adjlist[node]:
        if not visited[neighbor]:
            dfs(neighbor, visited, stack, adjlist)
    
    stack.append(node)

def topologicalSort(n, edges):
    adjlist = defaultdict(list)
    for u, v in edges:
        adjlist[u].append(v)
    
    # print(adjlist)
    visited = [False] * (n + 1)
    stack = []

    for i in range(1, n + 1):
        if not visited[i]:
            dfs(i, visited, stack, adjlist)
    
    # print(adjlist)
    # print(stack)
    ans = []
    while stack:
        ans.append(stack.pop())
    
    return ans

n = 6
edges = [[1,2],[1,3],[2,4],[3,4],[4,5],[4,6],[5,6]]
print(topologicalSort(n, edges))