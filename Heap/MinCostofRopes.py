import heapq
ropes = [4,3,2,6]
pq = []
for length in ropes:
    heapq.heappush(pq, length)

ans = 0
while len(pq) > 1:
    a = heapq.heappop(pq)
    b = heapq.heappop(pq)
    sum_ = a + b
    ans += sum_
    heapq.heappush(pq, sum_)

print('min cost to merge ropes', ans)