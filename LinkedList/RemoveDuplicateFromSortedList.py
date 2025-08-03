def Duplicate(head):
    # if no or one element in list, means no one element are duplicate
    if head == None or head.next == None:
        return head
    
    # it check curr data and curr -> next data for find dupliacte node
    curr = head
    while curr.next != None:
        # if cuur and curr->next data are same , delete curr-> next data and point curr to next to next
        if curr.data == curr.next.data:
            curr.next = curr.next.next
        else:
            # if data not same
            curr = curr.next

    return head
 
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
    def DeleteDuplicate(self):
        self.head = Duplicate(self.head)

    def printlist(self):
        if self.head == None:
            return None
        
        temp = self.head
        while temp != None:
            print(temp.data, end=' ')
            temp = temp.next


l2 = linkedList()
l2.append(1)
l2.append(2)
l2.append(2)
l2.append(3)
l2.append(4)
l2.append(4)
l2.append(5)
l2.append(5)
l2.append(6)
l2.printlist()
l2.DeleteDuplicate()
print()
l2.printlist()