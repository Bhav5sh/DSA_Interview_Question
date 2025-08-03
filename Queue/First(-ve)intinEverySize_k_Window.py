from collections import deque

arr = [2,9,-1,0,-3,-4,-7,89,10,21,78,-22,-2,6,-9,-78]
queue = deque()
k = 3
ans = []

# solve answer for first k size window
for i in range(k):
    if arr[i] < 0:
        queue.append(i)

if len(queue) == 0:
    ans.append(0)
else:
    ans.append(arr[queue[0]])

# solve for remaining windows
for i in range(k, len(arr)):
    # removal from left
    if len(queue) != 0 and i - queue[0] >= k:
        queue.popleft()

    # add from right
    if arr[i] < 0:
        queue.append(i)
    
    if len(queue) == 0:
        ans.append(0)
    else:
        ans.append(arr[queue[0]])

print(ans)
    


