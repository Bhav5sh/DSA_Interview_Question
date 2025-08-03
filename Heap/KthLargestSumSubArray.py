import heapq

arr = [1,2,6,4,3,2]
k = 3

# take min_heap for k largest sum subarray
pq = []
for i in range(len(arr)):
    sum_ = 0
    for j in range(i, len(arr)):
        sum_ += arr[j]
        if len(pq) < k:
            heapq.heappush(pq, sum_)
        else: 
            if sum_ > pq[0]:
                heapq.heappop(pq)
                heapq.heappush(pq, sum_)

print('kth largest sum subarray', pq[0])

        