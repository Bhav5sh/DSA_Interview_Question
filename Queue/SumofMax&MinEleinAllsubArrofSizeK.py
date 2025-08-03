from collections import  deque


def solve(arr, k):
    maxi = deque()
    mini = deque()

    # solve for first window
    for i in range(k):
        
        # insert element in decreasing order 
        while len(maxi) != 0 and arr[maxi[-1]] <= arr[i]:
            maxi.pop()
        
        # insert element in increasing order 
        while len(mini) != 0 and arr[mini[-1]] >= arr[i]:
            mini.pop()

        maxi.append(i)
        mini.append(i)
    
    sum = arr[maxi[0]] + arr[mini[0]]

    for i in range(k, len(arr)):

        # next window

        # removal

        while len(maxi) != 0 and i - maxi[0] >= k:
            maxi.popleft()

        while len(mini) != 0 and i - mini[0] >= k:
            mini.popleft()
        
        # addition

        # insert element in decreasing order 
        while len(maxi) != 0 and arr[maxi[-1]] <= arr[i]:
            maxi.pop()
        
        # insert element in increasing order 
        while len(mini) != 0 and arr[mini[-1]] >= arr[i]:
            mini.pop()

        maxi.append(i)
        mini.append(i)

        
        sum += arr[maxi[0]] + arr[mini[0]]

    return sum
         


arr = [2,5,-1,7,-3,-1,-2]
k = 4
print(solve(arr, k))