def heapify(arr, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and arr[largest] < arr[left]:
        largest = left
    
    if right < n and arr[largest] < arr[right]:
        largest = right

    if largest != i:
        arr[largest], arr[i] = arr[i], arr[largest]
        heapify(arr, n, largest)

# T.C --> O(N log N)
# S.C --> O(N)
def heapSort(arr):
    # step 1: build heap
    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    print('arr', arr)
    size = n - 1

    while size > 0:
        # step 2: swap top element of max_heap(first element of array) to last element of array
        arr[0], arr[size] = arr[size], arr[0]
        size -= 1

        # step 3: take correct position to root node(first data of array)
        heapify(arr, size + 1, 0)

arr = [45,60,55,70,50]
heapSort(arr)

print('printing element by heapsort')
for num in arr:
    print(num, end=' ')
