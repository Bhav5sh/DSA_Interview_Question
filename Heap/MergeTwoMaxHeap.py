def heapify(arr, i, n):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and arr[left] > arr[largest]:
        largest = left
    
    if right < n and arr[right] > arr[largest]:
        largest = right
    
    if largest != i:
        arr[largest], arr[i] = arr[i], arr[largest]
        heapify(arr, largest, n)

max_heap1 = [100, 90, 70, 25, 67, 89, 57, 41]
max_heap2 = [18, 16, 10, 9, 2, 44, 78]

# build max_heap of arr1
n1 = len(max_heap1)
for i in range(n1//2 - 1, -1, -1):
    heapify(max_heap1, i, n1)

# build max_heap of arr2
n2 = len(max_heap2)
for i in range(n2//2 - 1, -1, -1):
    heapify(max_heap2, i, n2)

# step 1: insert all elements of both heaps into new array
arr = []
for num in max_heap1:
    arr.append(num)
  
for num in max_heap2:
    arr.append(num)

n = n1 + n2
# step 2: covert new array into heap
for i in range(n // 2 - 1, -1, -1):
    heapify(arr, i, n)

print('printing element of merge max_heap')
for num in arr:
    print(num, end=' ')