from collections import defaultdict

def dfs(node, parent, visited, adjlist):
        visited[node] = True

        for neighbor in adjlist[node]:
            if visited[neighbor] and neighbor != parent:
                return True
            
            if not visited[neighbor]:
                dfs(neighbor, node, visited, adjlist)
        
        return False

def valid_tree(n, edges):
        adjlist = defaultdict(list)
        for u, v in edges:
            adjlist[u].append(v)
            adjlist[v].append(u)
        
        visited = [0] * n

        for i in range(n):
            if not visited[i]:
                ans = dfs(i, -1, visited, adjlist)
                if ans: # cycle is present means not valid tree
                    return False
        
        return True

# n = 5
# edges = [[0, 1], [0, 2], [0, 3], [1, 4]]

n = 5
edges = [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]

print(valid_tree(n, edges))