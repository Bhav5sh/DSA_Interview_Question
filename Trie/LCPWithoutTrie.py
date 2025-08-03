# arr = ['coding', 'codezer', 'codeingning', 'coders']
arr = ['bhawesh', 'bhavesh', 'bhavna', 'bhavya', 'bhanu', 'bhaghyashri']
n = len(arr)

firstString = arr[0]
lcp = ''
for i in range(len(firstString)):
    char = firstString[i]
    match = True
    for j in range(1, n):
        if arr[j][i] != char:
            match = False
            break
    
    if match:
        lcp += char
    else:
        break

print('longest common prefix', lcp)
# T.C --> O(m * n)
# S.C --> O(1)