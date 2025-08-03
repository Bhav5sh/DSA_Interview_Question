# union by rank and path compression

def find_Parent(node, parent):
    # base case
    if parent[node] == node:
        return node
    
    parent[node] = find_Parent(parent[node], parent)        # path compression
    return parent[node]


def union(u, v, parent, rank):
    UlParent_u = find_Parent(u, parent) 
    UlParent_v = find_Parent(v, parent)

    if UlParent_u == UlParent_v:
        return True
    
    if rank[UlParent_u] == rank[UlParent_v]:
        parent[UlParent_v] = UlParent_u
        rank[UlParent_u] += 1
    elif rank[UlParent_u] > rank[UlParent_v]:
        parent[UlParent_v] = UlParent_u
    else:
        parent[UlParent_u] = UlParent_v
    
    return False


def disjoinSetUnion(n):

    # make rank array for components
    rank = [0] * (n + 1)

    # make parent array and make parent of every node to itself 
    parent = [0] * (n + 1)
    for i in range(n + 1):
        parent[i] = i
    
    union(1, 2, parent, rank)

    union(2, 3, parent, rank)

    union(6, 7, parent, rank)

    union(5, 6, parent, rank)

    if union(3, 7, parent, rank):
        print('3, 7 belong to ssame componet')
    else:
        print('3, 7 not belong to same componet')
    
    if union(5, 3, parent, rank):
        print('5, 3 belong to same componet')
    else:
        print('5, 3 not belong to same componet')

n = 7
disjoinSetUnion(n)