from collections import defaultdict, deque

def shortestPath(src, destination, n, edges):       # using BFS
    adjlist = defaultdict(list)
    for u, v in edges:
        adjlist[u].append(v)
        adjlist[v].append(u)
    
    q = deque()
    visited = [False] * (n + 1)
    parent = [-1] * (n + 1)
    q.append(src)
    visited[src] = True

    while q:
        front = q.popleft()

        for neighbor in adjlist[front]:
            if not visited[neighbor]:
                q.append(neighbor)
                visited[neighbor] = True
                parent[neighbor] = front

    ans = []
    shortestDistance = 0
    while destination != src:
        shortestDistance += 1  
        ans.append(destination) 
        destination = parent[destination]

    ans.append(src)

    return ans[::-1]
    # return shortestDistance

src = 1
destination = 8
n = 8
edges = [[1,2],[1,3],[1,4],[2,5],[3,8],[4,6],[5,8],[6,7],[7,8]]
print(shortestPath(src, destination, n, edges))

