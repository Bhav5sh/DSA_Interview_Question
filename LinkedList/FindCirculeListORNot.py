# find circular or not  in an list
def circular(head):
    temp = head.next
    while temp != None and temp != head:
        temp = temp.next
    
    return temp == head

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
        else:            
            temp = self.head
            while temp.next != None and temp.next != self.head:
                temp = temp.next

            temp.next =  n

        # it point last node to head node, for creating circular list
        n.next = self.head
    
    def IscircularList(self):
        if circular(self.head):
            print('list is circular')
        else:
            print('list is not circular')
        
    def printlist(self):
        if self.head == None:
            return None
        
        temp = self.head
        while temp != None:
            print(temp.data, end=' ')
            temp = temp.next

l2 = linkedList()
l2.append(11)
l2.append(22)
l2.append(33)
l2.append(44)
l2.append(55)
l2.append(66)
# l2.printlist()
print()
l2.IscircularList()
