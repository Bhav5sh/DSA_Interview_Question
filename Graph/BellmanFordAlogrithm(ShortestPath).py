def bellmanFordAlgorithm(src, desti, n, edges):

    dist = [float('inf')] * (n + 1)
    dist[src] = 0

    # step 1: apply distance formula (n - 1) times
    for i in range(1, n):     
        for u, v, w in edges:
            if dist[u] != float('inf') and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
    
    # step 2: apply one more time distance formula
    dist_update = False
    for u, v, w in edges:
        if dist[u] != float('inf') and dist[u] + w < dist[v]:
            dist_update = True
            dist[v] = dist[u] + w
            break
    
    if dist_update:
        print('negative cycle present, we can not find shortest path')
    else:
        print('no negative cycle present')
        return dist[desti]
    
src = 1
desti = 3
n = 3
edges = [[1,2,2],[2,3,-1],[1,3,2]]
print(f'shortest distance from {src} to {desti}', bellmanFordAlgorithm(src, desti, n, edges))