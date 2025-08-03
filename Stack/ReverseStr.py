stack = []
str = 'i am hero'
n = len(str)
i = 0
while i < n:
    stack.append(str[i])
    i += 1

reverse = ''
while len(stack) != 0:
    reverse += stack.pop()


print('original string', str)
print('reversed string', reverse)