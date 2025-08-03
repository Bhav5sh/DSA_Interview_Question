# for 1 based indexing
# heapify for max_heap

def heapify(arr, n, i):

    largest = i
    left = 2 * i
    right = 2 * i + 1

    if left <= n and arr[largest] < arr[left]:
        largest = left

    if right <= n and arr[largest] < arr[right]:
        largest = right
    
    if largest != i:
        arr[largest], arr[i] = arr[i], arr[largest]
        heapify(arr, n, largest)
    
arr = [-1, 54, 53, 55, 52, 50]
n = 5

for i in range(n// 2, 0, -1):
    heapify(arr, n, i)

print('print heap element')
for i in range(1, len(arr)):
    print(arr[i], end=' ')
