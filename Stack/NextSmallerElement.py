def nextSmallerElement(arr):
    n = len(arr)
    stack = []
    stack.append(-1)

    ans = [0]*n
    
    for i in range(len(arr)-1, -1 , -1):
        curr = arr[i]
        # pop top elemet from stack for curr mina
        while stack[-1] != -1 and stack[-1] >= curr:
            stack.pop()
        # next small elemet on stack top
        ans[i] = stack[-1]
        stack.append(curr)
    
    return ans


arr = [2,4,5,1,9,5,7,4,3,5,8,9]
next_min = nextSmallerElement(arr)
print(next_min)