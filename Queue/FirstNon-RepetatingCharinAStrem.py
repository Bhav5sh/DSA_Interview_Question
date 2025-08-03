from collections import deque, defaultdict

stream = 'abababa'
q = deque()
count = defaultdict(int)
ans = ''

for char in stream:
    count[char] += 1
    q.append(char)
    # front char is repeting pop_front  from Q
    while len(q) != 0 and count[q[0]] > 1:
        q.popleft()
    
    # Q is empty add #  and Q not empty add front char of q
    if len(q) == 0:
        ans += '#'
    else:
        ans += q[0]

print(ans)