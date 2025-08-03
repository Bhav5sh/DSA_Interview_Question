def merge(first, second):
    if first == None:
        return second

    if second == None:
        return first
    
    if first.next == None:
        first.next = second
        return first
    
    curr1 = first
    next1 = curr1.next
    curr2 = second
    next2 = curr2.next

    while next1 != None and curr2 != None:
        if curr2.data >= curr1.data and curr2.data <= next1.data:
            curr1.next = curr2
            next2 = curr2.next
            curr2.next = next1

            curr1 = curr2
            curr2 = next2
        else:
            curr1 = next1
            next1 = next1.next
            if next1 == None:
                curr1.next = curr2
                return first
            
    return first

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

    def mergeTwoSortedList(first, second):
        if first.head.data<=second.head.data:
            first.head = merge(first.head, second.head)
        else:
            first.head = merge(second.head, first.head)

    def printlist(self):
        if self.head == None:
            return None
        
        temp = self.head
        while temp != None:
            print(temp.data, end=' ')
            temp = temp.next

l1 = linkedList()
l2 = linkedList()
l1.append(4)
l1.append(8)
l1.append(10)
l2.append(1)
l2.append(6)
l2.append(12)
l1.printlist()
print()
l2.printlist()
l1.mergeTwoSortedList(l2)
print()
l1.printlist()
# l2.printlist()



