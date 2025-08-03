def Duplicate(head):
    # if zero or one element in list , means no one duplaicate node in list 
    if head == None or head.next == None:
        return head
    
    # insilized 1st node visited 
    visited = {head.data:True}
    prev = head
    curr = head.next
    while curr != None:
        # if any elment present in map delete curr element and move curr pointer 
        if curr.data in visited:
            prev.next = curr.next
            curr = curr.next
        else:
            # if curr->data is not visited, it mark as visited and move prev and curr pointer
            visited[curr.data] = True
            prev = curr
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
l2.append(4)
l2.append(3)
l2.append(2)
l2.append(4)
l2.append(1)
l2.append(3)
l2.append(1)
l2.append(4)
l2.append(2)
l2.printlist()
l2.DeleteDuplicate()
print()
l2.printlist()