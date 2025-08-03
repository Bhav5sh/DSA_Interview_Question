from collections import deque
queue = deque([10,20,30,40,50,60,70,80,90,100,200,300,400])
n = len(queue)
k = 5
stack = []
i = 0
# fetch first k elemnt from queue ans push into stack
while i < k:
    front_val =  queue.popleft()
    stack.append(front_val)
    i += 1

# fetch k element from stack and push_back into queue  
while stack:
    topVal = stack.pop()
    queue.append(topVal)

# first n - k element from queue pop and push_back in Q

rem = n - k

while rem:
    val = queue.popleft()
    queue.append(val)
    rem -= 1

print(queue)
