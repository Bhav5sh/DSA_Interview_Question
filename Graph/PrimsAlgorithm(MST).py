from collections import defaultdict
import heapq

def primsAlgorithm(n, edges):
    # step 1: make graph
    adjlist = defaultdict(list)
    for u, v, w in edges:
        adjlist[u].append((v, w))
        adjlist[v].append((u, w))

    key = [float('inf')] * (n + 1) 
    mst = [False] * (n + 1)
    parent = [-1] * (n + 1)

    key[0] = 0
    parent[0] = -1

    for i in range(n):
        # find mini node of key
        mini = float('inf')
        u = 0

        for j in range(n):
            if mst[j] == False and key[j] < mini:
                mini = key[j]
                u = j
        
        # mark true of mini node in mst
        mst[u] = True

        # update adjacent nodes
        for v, w in adjlist[u]:
            if mst[v] == False and w < key[v]:
                key[v] = w
                parent[v] = u
        
        
        result = []
        cost = 0
        for i in range(1, n):
            result.append(((parent[i], i), key[i]))
            cost += key[i]

    # return result
    return cost


n = 5
edges = [[0,1,2],[0,3,6],[1,2,3],[1,3,8],[1,4,5],[2,4,7]]
print(primsAlgorithm(n, edges))