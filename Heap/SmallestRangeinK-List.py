import heapq

class Node:
    def __init__(self, data, row, col):
        self.data = data
        self.row = row
        self.col = col
    
    # define self compersion on custom object
    def __lt__(self, other):
        return self.data < other.data
    
    def __repr__(self):
        return self.data
    
arrays = [[8,10,11],[2,3,20],[5,6,12]]

pq = []
mini = float('inf')
maxi = float('-inf')

k = len(arrays)
for i in range(k):
    heapq.heappush(pq, Node(arrays[i][0], i, 0))
    maxi = max(maxi, arrays[i][0])
    mini = min(mini, arrays[i][0])

ansStart = mini
ansEnd = maxi

while pq:
    temp = heapq.heappop(pq) 
    mini = temp.data
    row = temp.row
    col = temp.col

    if maxi - mini < ansEnd - ansStart:
        ansStart = mini
        ansEnd = maxi
    
    if col + 1 < len(arrays[row]):  # next element exist in same array
        maxi = max(maxi, arrays[row][col + 1])
        heapq.heappush(pq, Node(arrays[row][col + 1], row, col + 1))
    else:   # not exist next element 
        break

print('smallest range and at least 1 element come in range of all k list', [ansStart, ansEnd])