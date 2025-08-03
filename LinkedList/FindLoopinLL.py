# this find the loop is present or not in list. if present than give begining node of loop
def LoopDetection(head):
    visited = {}
    temp = head
    while temp != None:
        # if visited.get(temp, False) == True:
        if temp in visited:
            # loop is present
            print('begning node of loop', temp.data)
            return True
        visited[temp] = True
        temp = temp.next
    # loop is not present
    return False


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
            # if condition check second node in null or not
            if self.head.next == None:
                self.head.next = n
                return            
            temp = self.head.next
            # it find last -> next node , that is null or second node from first
            while temp.next != None and temp.next != self.head.next:
                temp = temp.next

            temp.next =  n 
            # by this last node point to second node from first, for creating loop 
            n.next = self.head.next
    
    def FindLoop(self):
        if LoopDetection(self.head):
            print('Loop is present in list')
        else:
            print('Loop is not present in list')

    def printlist(self):
        if self.head == None:
            return None
        
        temp = self.head
        while temp != None:
            print(temp.data, end=' ')
            temp = temp.next



l2 = linkedList()
l2.append(11)
l2.append(12)
l2.append(13)
l2.append(14)
l2.append(15)
l2.append(16)
# l2.printlist()
l2.FindLoop()
