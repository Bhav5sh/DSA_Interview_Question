def pervSmallerElement(arr, idx):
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


def nextSmallerElement(arr, idx):
    n = len(arr)
    stack  = []
    stack.append(-1)

    ans = [0]*n
    for i in range(n-1,-1,-1):
        curr = arr[i]

        while stack[-1] != -1 and arr[stack[-1]] >= curr:
            stack.pop()

        ans[i] = stack[-1]
        stack.append(i)

    return ans[idx]
        

def largestAreainHistogram(arr):
    n = len(arr)
    
    max_area = 0
    for i in range(n):
        length = arr[i]
        next = nextSmallerElement(arr, i)
        prev = pervSmallerElement(arr, i)

        if next == -1:
            next = n

        width = next - prev - 1

        max_area = max(max_area, length*width)

    return max_area


def maxRectangleinBinaryMatrix(matrix):
    rows = len(matrix)
    cols = len(matrix[0])
    # find area for 1st row
    max_area = largestAreainHistogram(matrix[0])

    # add value prev row value in remaining rows value
    for i in range(1, rows):
        for j in range(cols):
            if matrix[i][j] != 0:
                matrix[i][j] = matrix[i][j] + matrix[i-1][j]
        
        # calculate area for remaining rows
        newArea =  largestAreainHistogram(matrix[i])

        max_area = max(max_area, newArea)

    return max_area

matrix = [[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,1,0]]
area = maxRectangleinBinaryMatrix(matrix)
print(area)