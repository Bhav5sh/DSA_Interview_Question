import heapq

class listNode:
    def __init__(self, data):
        self.data = data
        self.next = None

    # define self compersion on custom object
    def __lt__(self, other):
        return self.data < other.data

    def __repr__(self):
        return self.data
    
#   [[1,2,3,45,50],[6,7,8,90,100],[11,12,13,54,65],[20,21,22,23,24,24],[30,31,32,33,34,35]]

class Sll:
    def __init__(self):
        self.head = None
        self.tail = None
    
    def insertAtlast(self, data):
        newNode = listNode(data)
        if self.head == None:   # list empty
            self.head = newNode
            self.tail = self.head
        else:   # list not empty then insert at tail
            self.tail.next = newNode
            self.tail = newNode

# build array of k sorted linked list 
listarray = []

for i in range(5):  # k list
    headi =  Sll()
    print(f'insert element of list{i}')
    for j in range(5): # 5 nodes in each list
        headi.insertAtlast(int(input()))
    
    listarray.append(headi.head)

min_heap = []
k = len(listarray)
print('total list', k)
# step 1: insert first element of each linked list
for i in range(k):
    heapq.heappush(min_heap, listarray[i])

# step 2: build ans list
head = None
tail = None

while len(min_heap) > 0:
    temp = heapq.heappop(min_heap)
    if temp.next != None:
        heapq.heappush(min_heap, temp.next)
    
    if head == None:
        head = temp
        tail = head
    else:
        tail.next = temp
        tail = temp

print('print all  element of result list')

temp = head
while temp != None:
    print(temp.data, end=' ')
    temp = temp.next

# T.C --> O(N*K logK)
# S.C --> O(k)