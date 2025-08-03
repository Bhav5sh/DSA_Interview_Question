def Merge(down, right):
    if down == None:
        return right
    
    if right == None:
        return down
    
    flattenHead = Node(-1)
    temp = flattenHead

    while down != None and right != None:
        if down.data < right.data:
            temp.next = down
            temp = down
            down = down.child if down.next == None else down.next
        else:
            temp.next = right
            temp = right
            right = right.child if right.next == None else right.next
        
    while down != None:
        temp.next = down
        temp = down
        down = down.child if down.next == None else down.next
    
    while right != None:
        temp.next = right
        temp = right
        right = right.child if right.next == None else right.next
    
    flattenHead = flattenHead.next
    return flattenHead

def flatten(head):
    # base case
    if head == None or head.next == None:
        return head
    
    down = head
    right = head.next
    down.next = None

    print(down.data, right.data)
    right = flatten(right)

    ans = Merge(down, right)
    print(ans.data)
    return ans


class Node:
    def __init__(self, data = 0, next = None, child = None):
        self.data = data
        self.next = next
        self.child = child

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

    def AddChild(self, val1, childList):
        temp  = self.head

        while temp != None:
            if  temp.data == val1:
                break
            temp = temp.next

        temp.child = childList.head

    def FlattenLL(self):
        self.head = flatten(self.head)

    def printlist(self):
        if self.head == None:
            return None
        
        temp = self.head
        while temp != None:
            print(temp.data, end=' ')
            temp = temp.next

    def ShowChild(self):
        temp = self.head

        while temp != None:
            print('parent Node', temp.data, end= ' ')
            if temp.child != None:
                print(' child node')
                temp1 = temp.child
                while temp1 != None:
                    print(temp1.data, end=' ' )
                    temp1 = temp1.next
            else:
                print('no child')
            temp = temp.next

l1 = linkedList()
l1.append(1)
l1.append(4)
l1.append(6)
l1.append(9)
l1.append(20)
l1.printlist()
child1 = linkedList()
child1.append(2)
child1.append(5)
child1.append(8)
child2 = linkedList()
child2.append(7)
child2.append(12)
child3 = linkedList()
child3.append(15)
child4 = linkedList()
child4.append(19)
child5 = linkedList()
child5.append(25)

l1.AddChild(1, child1)
l1.AddChild(4, child2)
l1.AddChild(6, child3)
l1.AddChild(9, child4)
l1.AddChild(20, child5)
print()
l1.ShowChild()
print()
l1.FlattenLL()
l1.printlist()