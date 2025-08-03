def Split(head):
    slow = head
    fast = head.next

    while fast != head and fast.next != head:
        fast = fast.next.next
        slow = slow.next

    mid = slow

    firstHalfHead = head
    secondHalfHead = mid.next

    mid.next = firstHalfHead

    fast.next = secondHalfHead

    # return secondHalfHead
    return firstHalfHead



class Node:
    def __init__(self, data = 0, next = None, random = None):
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
        while temp.next != None and temp.next != self.head:
            temp = temp.next

        temp.next =  n
        n.next = self.head

    def SplitintoTwoCircularHalfs(self):
        self.head = Split(self.head)

    def printlist(self):
        if self.head == None:
            return None
        
        temp = self.head
        while temp != None and temp.next != self.head:
            print(temp.data, end=' ')
            temp = temp.next

        print(temp.data)

l1 = linkedList()
l1.append(1)
l1.append(2)
l1.append(3)
l1.append(4)
l1.append(5)
l1.append(6)
l1.printlist()
print()
l1.SplitintoTwoCircularHalfs()
l1.printlist()