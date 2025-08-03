def reverKgroup(head, k):
    # base case
    if head == None or  head.next == None:
        return head
    
    count = 0
    prev = None
    next = None
    curr = head

    # it reverse first k node
    while curr != None and count < k:
        next = curr.next
        curr.next = prev
        prev = curr 
        curr = next
        count += 1

    head.next = reverKgroup(curr, k)

    return prev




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
    
    def reverseInKgroup(self, k):
        reversehead = reverKgroup(self.head, k)
        self.head = reversehead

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
l2.printlist()
print()
l2.reverseInKgroup(5)
l2.printlist()