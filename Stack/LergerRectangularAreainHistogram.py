# it find the prev smaller element index
def pervSmallerElementt(arr, idx):
    n = len(arr)
    stack = []
    stack.append(-1)

    ans = [0]*n

    for i in range(n):
        curr = arr[i]

        while stack[-1] != -1 and arr[stack[-1]] >= curr:
            stack.pop()

        ans[i] = stack[-1]
        stack.append(i)

    return ans[idx]


# it find the next smaller element index
def nextSmallerElement(arr, idx):
    n = len(arr)

    stack =  []
    stack.append(-1)

    ans = [0]*n

    for i in range(n - 1 , -1, -1):
        curr = arr[i]

        while stack[-1] != -1 and arr[stack[-1]] >= curr:
            stack.pop()

        ans[i] = stack[-1]
        
        stack.append(i)

    return ans[idx]



def largestRectangular_Areain_Histogram(arr):
    n = len(arr)

    max_area = 0
    for i in range(n):
        length = arr[i]
        next = nextSmallerElement(arr, i)
        prev = pervSmallerElementt(arr, i)

        if next == -1:
            next = n
        
        width = next - prev - 1
        
        max_area = max(max_area, length*width)

    return max_area


arr = [2,4,7,1,9,2,8,2,4,6,7,8,9,1,7,9]
area = largestRectangular_Areain_Histogram(arr)
print(area)
