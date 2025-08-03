def NextLargerElement(arr):
    n = len(arr)
    stack = []
    stack.append(-1)

    ans = [0]*n
    for i in range(n-1,-1,-1):
        curr = arr[i]
        # remove smaller element for curr element
        while stack[-1] != -1 and stack[-1] <= curr:
            stack.pop()

        ans[i] = stack[-1]
        stack.append(curr) 

    return ans

arr = [2,4,5,1,9,5,7,4,3,5,8,9]
next_max = NextLargerElement(arr)
print(next_max)
