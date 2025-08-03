# floyd's cycle detection algorithm    

def FloydCycleDetection(head):
    if head == None:
        return None
    slow = head
    fast = head
    # fast pointer move 2 steps and slow pointer move 1 step  
    while slow != None and fast != None:
        fast = fast.next
        if fast != None:
            fast = fast.next

        slow = slow.next

        if slow == fast:
            # print('loop detection point', fast.data)
            return slow
    # else loop is not present
    return None

def GetBegningNodeofLoop(head):
    if head == None:
        return None
    Intersection = FloydCycleDetection(head)
    # if cycle not in list
    if Intersection == None:
        return None
    
    slow = head
    while slow != Intersection:
        slow = slow.next
        Intersection = Intersection.next
    
    return slow


def RemoveLoopFromList(head):
    if head == None:
        return None
    startofLoop = GetBegningNodeofLoop(head)
    # if loop not in list
    if startofLoop == None:
        return None

    
    temp = startofLoop
    while temp.next != startofLoop:
        temp = temp.next

    # it remove loop or cycle from list
    temp.next = None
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

    def CycleDetection(self):
        meetPoint = FloydCycleDetection(self.head)
        if meetPoint:
            print('Loop detected at', meetPoint.data)
        else:
            print('Loop not detected')

    def BegingNode(self):
        starting = GetBegningNodeofLoop(self.head)
        if starting:
            print('Begning node of loop', starting.data)
        else:
            print('loop not in list')

    def RemoveLoop(self):
        remove = RemoveLoopFromList(self.head)
        if remove:
            self.head = remove
            print('removed')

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
l2.append(17)
l2.append(18)
l2.append(19)
l2.CycleDetection()
l2.BegingNode()
l2.RemoveLoop()
l2.printlist()
