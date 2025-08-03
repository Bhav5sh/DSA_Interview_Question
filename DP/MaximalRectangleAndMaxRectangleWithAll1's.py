def nextSmaller(histogram):
    n = len(histogram)
    stack = []
    stack.append(-1)
    ans = [0] * n

    for i in range(n - 1, -1, -1):
        while stack[-1] != -1 and histogram[stack[-1]] >= histogram[i]:
            stack.pop()
        
        if stack[-1] == -1:
            ans[i] = n
        else:
            ans[i] = stack[-1]

        stack.append(i)
    
    return ans

def prevSmaller(histogram):
    n = len(histogram)
    stack = []
    stack.append(-1)
    ans = [0] * n

    for i in range(n):
        while stack[-1] != -1 and histogram[stack[-1]] >= histogram[i]:
            stack.pop()
        
        ans[i] = stack[-1]

        stack.append(i)
    
    return ans

def largestArea(histogram, prev, next):
    n = len(histogram)
    max_area = 0
    for i in range(n):
        height = histogram[i]
        width = next[i] - prev[i] - 1

        area = height * width
        max_area = max(max_area, area)

    return max_area

def maximalRectangle(matrix):
    row = len(matrix)
    col = len(matrix[0])
    max_area = 0
    histogram = [0] * col

    for i in range(row):
        for j in range(col):
            if matrix[i][j] == 0:
                histogram[j] = 0
            else:
                histogram[j] += 1

        prev = prevSmaller(histogram)
        next = nextSmaller(histogram)
        area = largestArea(histogram, prev, next)

        max_area = max(max_area, area) 

    return max_area

matrix = [[1,0,1,0,0],[1,0,1,1,1],[1,1,1,1,1],[1,1,1,1,1]]
print(maximalRectangle(matrix))
