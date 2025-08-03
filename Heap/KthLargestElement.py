import heapq

arr = [7, 10, 4, 20, 15]
k = 3

# step 1: insert first k element in min_heap
min_heap = []
for i in range(k):
    heapq.heappush(min_heap, arr[i])

# step 2: for rest elements, if element is large than top element of min_heap,do pop and push

for i in range(k, len(arr)):
    element = arr[i]
    if element > min_heap[0]:
        heapq.heappop(min_heap)
        heapq.heappush(min_heap, element)

# at the end, we have k largest element of array in min_heap

print('kth largest element', min_heap[0])

# T.C --> O(n logK)
# S.c --> O(K)
