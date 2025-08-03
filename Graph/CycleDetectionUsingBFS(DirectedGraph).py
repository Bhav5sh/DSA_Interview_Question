from collections import defaultdict, deque

def CycleDetection(n, edges):
    adjlist = defaultdict(list)
    indegree = [0] * (n + 1)
    for u, v in edges:
        adjlist[u].append(v)
        indegree[v] += 1
    
    q = deque()

    for node in range(1, len(indegree)):
        if indegree[node] == 0:
            q.append(node)

    ans = []
    while q:
        front = q.popleft()
        ans.append(front)

        for neighbor in adjlist[front]:
            indegree[neighbor] -= 1

            if indegree[neighbor] == 0:
                q.append(neighbor)

    # verify topological sort order in valid or not
    if len(ans) == n:   # valid topological sort --> no cycle 
        return False
    else:   # invalid topological sort --> cycle persent 
        return True
    

# n = 5
# edges = [[1,2],[1,3],[2,5],[3,5],[5,4]]
# n = 6
# edges = [[1,2],[1,3],[2,4],[3,4],[4,5],[4,6],[5,6]]
n = 8
edges = [[1,2],[2,3],[2,4],[3,7],[3,8],[4,5],[5,6],[6,4],[8,7]]
print(CycleDetection(n, edges))