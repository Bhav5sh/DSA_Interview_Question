from collections import defaultdict, deque

def khanSAlgorithm(n, edges):
    # step 1: make graph and find indegree of all nodes
    adjlist = defaultdict(list)
    indegree = [0] * (n + 1)

    for u, v in edges:
        adjlist[u].append(v)
        indegree[v] += 1
    
    # step 2: insert all nodes indegree of 0
    q = deque()
    
    for node in range(1, len(indegree)):
        if indegree[node] == 0:
            q.append(node)
    
    # step 3: do BFS
    ans = []
    while q:
        front = q.popleft()
        ans.append(front)

        for neighbor in adjlist[front]:
            indegree[neighbor] -= 1

            if indegree[neighbor] == 0:
                q.append(neighbor)
    
    return ans

# n = 5
# edges = [[1,2],[1,3],[2,5],[3,5],[5,4]]
n = 6
edges = [[1,2],[1,3],[2,4],[3,4],[4,5],[4,6],[5,6]]
print(khanSAlgorithm(n, edges))