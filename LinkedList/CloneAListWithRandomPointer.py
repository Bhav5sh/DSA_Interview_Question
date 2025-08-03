# def insertAtTail(head, Tail, data):
#     newNode = Node(data)
#     if head == None:
#         head = newNode
#         Tail = newNode
#     else:
#         Tail.next = newNode
#         Tail = newNode


# T.C = O(N) + O(N) + O(N) + O(N) = O(N)
# S.C = O(1) 

def ColneListWithRandom(head):
    # step 1: create a clone list using next pointer
    temp = head
    cloneHead = None
    cloneTail  = None

    while temp != None:
        newNode = Node(temp.data)
        if cloneHead == None:
            cloneHead = newNode
            cloneTail = newNode
        else:
            cloneTail.next = newNode
            cloneTail = newNode 
        temp = temp.next
        # insertAtTail(cloneHead, cloneTail, temp.data) 
    
    # step 2: add clone node in between original list
    originalNode = head
    cloneNode = cloneHead

    while originalNode != None and cloneNode != None:
        next = originalNode.next
        originalNode.next = cloneNode
        originalNode = next

        next = cloneNode.next
        cloneNode.next = originalNode
        cloneNode = next


    # step 3: copy random pointer in clone list
    temp = head

    while  temp != None:
        if temp.next != None:
            temp.next.random = temp.random.next if temp.random != None else temp.random

        temp = temp.next.next

    # step 4: revert step 2
    originalNode = head
    cloneNode = cloneHead

    while originalNode != None and cloneNode != None:
        originalNode.next = cloneNode.next
        originalNode = originalNode.next

        if originalNode != None:
                cloneNode.next = originalNode.next
                cloneNode = cloneNode.next

    # return clone head
    return cloneHead


# def ColneListWithRandom(head):
#     # step 1: create a clone list using next pointer
#     temp = head
#     cloneHead = None
#     cloneTail  = None

#     while temp != None:
#         newNode = Node(temp.data)
#         if cloneHead == None:
#             cloneHead = newNode
#             cloneTail = newNode
#         else:
#             cloneTail.next = newNode
#             cloneTail = newNode 
#         temp = temp.next
#         # insertAtTail(cloneHead, cloneTail, temp.data) 

#     # step 2: map oldnode -> newnode or originalNode to cloneNode using map
#     oldToNewMap = {}
#     originalNode = head
#     cloneNode = cloneHead 

#     while originalNode != None:
#         oldToNewMap[originalNode] = cloneNode
#         originalNode = originalNode.next
#         cloneNode = cloneNode.next

#     # step 3: copy random pointer using mapping
#     originalNode = head
#     cloneNode = cloneHead

#     while originalNode != None:
#         cloneNode.random = oldToNewMap[originalNode.random]
#         originalNode = originalNode.next
#         cloneNode = cloneNode.next

#     return cloneHead

# T.C = O(N) + O(N) + O(N) = O(N) , N is number of nodes in LL
# S.C = O(N) , using extra map


class Node:
    def __init__(self, data = 0, next = None, random = None):
        self.data = data
        self.next = next
        self.random = random

class linkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        n = Node(data)
        if self.head == None:
            self.head = n
            return
        temp = self.head
        while temp.next != None:
            temp = temp.next

        temp.next =  n

    def ConnectRandom(self, val1, val2):
        temp = self.head

        while temp != None:
            if temp.data == val1:
                break
            temp = temp.next
        
        temp1 = self.head
        while temp1 != None:
            if temp1.data == val2:
                temp.random = temp1
                break
            temp1 = temp1.next
    
    def ColneList(self):
        self.head = ColneListWithRandom(self.head)

    def printlist(self):
        if self.head == None:
            return None
        
        temp = self.head
        while temp != None:
            print(temp.data, end=' ')
            temp = temp.next

    def printRandom(self):
        if self.head == None:
            return self.head
        
        temp = self.head
        while temp != None:
            if temp.random != None:
                print(temp.data, 'random data', temp.random.data , end=' ')
            else:
                print(temp.data, 'random pointer is Null ' , end=' ')
            temp = temp.next



l1 = linkedList()
l1.append(1)
l1.append(2)
l1.append(3)
l1.append(4)
l1.append(5)
l1.printlist()
print()
l1.ConnectRandom(1,3)
l1.ConnectRandom(2,1)
l1.ConnectRandom(3,5)
l1.ConnectRandom(5,3)
l1.ConnectRandom(4,3)
l1.printRandom()
print()
print('clone list')
print()
l1.ColneList()
l1.printlist()
print()
l1.printRandom()