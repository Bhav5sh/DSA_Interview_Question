from collections import deque

# q = deque([11,12,13,14,15,16,17,18])
# new_q = deque()
# half = len(q)//2
# i = 0
# while i < half:
#     print(i)
#     front_val = q.popleft()
#     new_q.append(front_val)
#     i += 1

# print(new_q)
# while new_q:
#     first = new_q.popleft()
#     q.append(first)
#     second = q.popleft()
#     q.append(second)

# print(q)

# use only stack
q = deque([11,12,13,14,15,16,17,18])
n = len(q)
stack = []
i = 0
while i < n // 2:
    front_val = q.popleft()
    stack.append(front_val)
    i += 1

while stack :
    top_val = stack.pop()
    q.append(top_val)

i = 0
while i < n //2:
    val = q.popleft()
    q.append(val)
    i += 1

i = 0
while i < n // 2:
    front_val = q.popleft()
    stack.append(front_val)
    i += 1

while stack :
    top_val = stack.pop()
    q.append(top_val)
    second = q.popleft()
    q.append(second)

print(q)