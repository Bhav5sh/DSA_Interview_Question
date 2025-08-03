from collections import deque

queue = deque([2,3,4,5,6,7,9])

print('normal order', queue)
stack = []

while queue:
    frontVal = queue.popleft()
    stack.append(frontVal)

while stack:
    topVal = stack.pop()
    queue.append(topVal)

print('reverse order', queue)

# T.C -> O(n)
# S.C -> O(n)