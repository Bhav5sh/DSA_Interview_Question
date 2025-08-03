import heapq

arr = [7,10,4,20,15]
k = 4
# step 1: make max_heap of first k element of array

max_heap = []
for i in range(k):
    heapq.heappush(max_heap, -arr[i])

# step 2: for rest elements, insert small element in max_heap if it will find

for i in range(k, len(arr)):
    element = arr[i]
    if element < -max_heap[0]:
        heapq.heappop(max_heap)
        heapq.heappush(max_heap, -element)

# at the end, we have k small element in max_heap 

print('kth smallest element', -max_heap[0])  
# T.C --> O(n logK)
# S.C --> O(K)