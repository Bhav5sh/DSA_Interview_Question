# 0 - based indexing
# heapify for min_heap

def heapify(arr, n, i):

    smallest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n  and arr[smallest] > arr[left]:
        smallest = left
    
    if right < n and arr[smallest] > arr[right]:
        smallest = right
    
    if smallest != i:
        arr[smallest], arr[i] = arr[i], arr[smallest]
        heapify(arr, n, smallest)

arr = [54, 53, 55, 52, 50]
n = len(arr)

for i in range(n // 2 - 1, -1, -1):
    heapify(arr, n, i)

print('printing heap elements')

for i in range(n):
    print(arr[i], end=' ')