import heapq
arrays = [[1,2,3,45,50],[6,7,8,90,100],[11,12,13,54,65],[20,21,22,23,24,24],[30,31,32,33,34,35]]

class Node(object):
    def __init__(self, data, row, col):
        self.data = data
        self.row = row
        self.col = col
    
    # define self compersion on custom object
    def __lt__(self, other):
        return self.data < other.data
    
    def __repr__(self):
        return self.data
    
ans = []
k = len(arrays)
# n = len(arrays[0])
min_heap = []
# step 1: insert first element of each array
for row in range(k):    # T.C -- O(K logk)
    heapq.heappush(min_heap, Node(arrays[row][0], row, 0))

while len(min_heap) > 0:    # total elements n * k
    temp = heapq.heappop(min_heap) 
    minVal = temp.data
    row = temp.row
    col = temp.col 
    ans.append(minVal)

    # step 2: insert next element of same array in min_heao , if possible 
    if col + 1 < len(arrays[row]):
        heapq.heappush(min_heap, Node(arrays[row][col + 1], row, col + 1))

print('merged array', ans)

# T.C --> O(N*k log K) and if N >>> K then O(N logK)
# S.C --> o(k) + O(N * K) = O(N*K)