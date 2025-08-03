# approach 2: optimized apprach, using fast and slow pointer 

def middle(head):
    slow = head
    fast = head.next

    while slow != None and fast != None:
        fast = fast.next
        if fast != None:
            fast = fast.next
        
        slow = slow.next

    return slow



# approach 1

# def middle(head):
#     if head == None:
#         return None

#     lenght = 0
#     temp = head
#     while temp != None:
#         lenght += 1
#         temp = temp.next

#     middle = 0
#     midPointer = head
#     while midPointer != None and middle < (lenght//2):
#         middle += 1
#         midPointer = midPointer.next

#     return midPointer


class Node:
    def __init__(self, data = 0, next = None):
        self.data = data
        self.next = next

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
    
    def middleNode(self):
        midpoint = middle(self.head)
        print('mid element', midpoint.data)
    
    def printlist(self):
        if self.head == None:
            return None
        
        temp = self.head
        while temp != None:
            print(temp.data, end=' ')
            temp = temp.next

l2 = linkedList()
l2.append(24)
# l2.append(34)
# l2.append(89)
# l2.append(67)
# l2.append(76)
# l2.append(21)
l2.printlist()
print()
l2.middleNode()
