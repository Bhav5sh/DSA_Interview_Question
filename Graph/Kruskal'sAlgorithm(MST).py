def find_parent(node, parent):
    #  base case
    if parent[node] == node:
        return node

    parent[node] = find_parent(parent[node], parent)        # path compression
    return parent[node]

def union(u, v, parent, rank):
    ULParent_u = find_parent(u, parent)
    ULParent_v = find_parent(v, parent)

    if ULParent_u == ULParent_v:
        return True
    
    if rank[ULParent_u] == rank[ULParent_v]:
        parent[ULParent_v] = ULParent_u
        rank[ULParent_u] += 1
    elif rank[ULParent_u] < rank[ULParent_v]:
        parent[ULParent_u] = ULParent_v
    else:
        parent[ULParent_v] = ULParent_u
    
    return False

def kruskalsAlgorithm(n, edges):
    parent = [0] * (n + 1)
    for i in range(n + 1):
        parent[i] = i

    rank = [0] * (n + 1)

    edges.sort(key = lambda x:x[2])
    MST_Cost = 0
    for u, v, w in edges:
        if union(u, v, parent, rank) == False:
            MST_Cost += w
    
    return MST_Cost

n = 6
edges = [[1,2,2],[1,4,1],[1,5,4],[4,5,9],[4,3,3],[2,4,3],[2,3,3],[2,6,7],[3,6,8]]
print(kruskalsAlgorithm(n, edges))