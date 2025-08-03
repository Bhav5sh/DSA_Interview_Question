from collections import defaultdict
import heapq

def dijkstrasAlgorithm(src, n, edges):
    adjlist = defaultdict(list)
    for u, v, w in edges:
        adjlist[u].append((v, w))
        adjlist[v].append((u, w))
    
    # print(adjlist)
    pq = [(0, 0)]
    dist = [float('inf')] * n
    dist[src] = 0

    while pq:
        nodeDist, u = heapq.heappop(pq)

        for v, w in adjlist[u]:
            if nodeDist + w < dist[v]:
                dist[v] = nodeDist + w
                heapq.heappush(pq, (dist[v], v))
        # print(pq)
    return dist


src = 0
# n = 4
# edges = [[0,1,5],[0,2,8],[1,2,9],[1,3,2],[2,3,6]]
n = 5
edges = [[0,1,7],[0,2,1],[0,3,2],[1,2,3],[1,4,1],[1,3,5],[3,4,7]]
print(dijkstrasAlgorithm(src, n, edges))