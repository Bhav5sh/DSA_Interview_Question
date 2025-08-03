import heapq

numStream = [5,3,1,7,9,6]

max_heap = []
min_heap = []
median = [0]
ans = []

def signum(a, b):
    if a == b:
        return 0
    elif a > b:
        return 1
    else: 
        return -1

def call_median(element, max_heap, min_heap, median):
    print(max_heap, min_heap)
    match(signum(len(max_heap), len(min_heap))):
        case 0: # for even stream
            if element > median[0]:    # element insert into right side of median
                heapq.heappush(min_heap, element)
                median[0] = min_heap[0]
                print('min_heap')
            else:   # element insert into left side of median
                heapq.heappush(max_heap, -element)
                median[0] = -max_heap[0]
                print('max_heap')
            
            print('from even', median[0])
        case 1:   # for odd lenght or left side lenght is grater than right side
            if element > median[0]:
                heapq.heappush(min_heap, element)
                median[0] = (-max_heap[0] + min_heap[0])//2
            else:
                heapq.heappush(min_heap, -max_heap[0])
                heapq.heappop(max_heap)
                heapq.heappush(max_heap, -element)
                median[0] = (-max_heap[0] + min_heap[0])//2
            
            print('from odd 1', median[0])
        case -1: # for odd length or right side lenght is grater that left side
            if element > median[0]:
                heapq.heappush(max_heap, -min_heap[0])
                heapq.heappop(min_heap)
                heapq.heappush(min_heap, element)
                median[0] = (-max_heap[0] + min_heap[0]) // 2
            else:
                heapq.heappush(max_heap, -element)
                median[0] = (-max_heap[0] + min_heap[0]) // 2

            print('from odd -1', median[0])
    return

for i in range(len(numStream)):
    element = numStream[i]
    call_median(element, max_heap, min_heap, median)
    ans.append(median[0])

print(max_heap, min_heap)
print('median of running stream', ans)
