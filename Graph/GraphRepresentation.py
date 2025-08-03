from collections import defaultdict

def adjancencyList(n, edges):
    adjList = {i:[] for i in range(n)}        # node --> [] List of adcacency nodes / neighbor nodes

    for u, v in edges:
        adjList[u].append(v)
        adjList[v].append(u)

    print('adjancency list represenation of graph')
    for i in range(n):
        print(f'node {i} -->', end= ' ')
        for neighbor in adjList[i]:
            print(f'{neighbor}', end=' ')

        print()

n = 3
edges = [[0, 1],[1,2],[2,0]]
adjancencyList(n, edges)

def adjancencyMatrix(n, edges):
    adjMat = [[0] * n for _ in range(n)]

    for u, v in edges:  # directed graph 
        adjMat[u][v] = 1

    
    print('print the graph')
    for i  in range(n):
        for j in range(n):
            if adjMat[i][j] == 1:
                print(f'edges of directed graph betweem {i} and {j} nodes 1')
    

n = 3
edges = [[0, 1],[1,2],[2,0]]
# adjancencyMatrix(n, edges)
