from collections import defaultdict

def dfs(node, visited, stack, adjlist):
    visited[node] = True

    for neighbor in adjlist[node]:
        if not visited[neighbor]:
            dfs(neighbor, visited, stack, adjlist)
    
    stack.append(node)

def dfs1(node, visited, transpose, ans):
    visited[node] = True
    ans.append(node)

    for neighbor in transpose[node]:
        if not visited[neighbor]:
            dfs1(neighbor, visited, transpose, ans)

def kosarajusAlgorithm(n, edges):
    adjlist = defaultdict(list)
    for u, v in edges:
        adjlist[u].append(v)
    
    # step 1: find topological sort order

    visited = [False] * n
    stack = []

    for i in range(n):
        if not visited[i]:
            dfs(i, visited, stack, adjlist)

    # step 2: transpose graph
    transpose = defaultdict(list)

    for u, v in edges:
        transpose[v].append(u)


    # step 3: call dfs in order of topological sort order
    visited1 = [False] * n
    sccCount = 0
    result = []

    while stack:
        node = stack.pop()
        ans = []
        if not visited1[node]:
            sccCount += 1
            dfs1(node, visited1, transpose, ans)
            result.append(ans)

    return result
    # return sccCount

n = 5
edges = [[0,1],[1,2],[2,0],[1,3],[3,4]]
print(kosarajusAlgorithm(n, edges))