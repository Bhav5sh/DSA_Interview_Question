# def insertAtTail(head, Tail, digit):
#     temp = Node(digit)
#     if head[0] == None: # list empty
#         head[0] = temp
#         Tail[0] = temp
#     else:
#         Tail[0].next =  temp
#         Tail[0] = temp


def add(first, second):
    carry = 0
    # anshead = [None]
    # ansTail  = [None]
    anshead = None
    ansTail  = None


    while first != None or second != None or carry != 0:
        val1 = 0
        if first != None:
            val1 = first.data
        
        val2 = 0
        if second != None:
            val2 = second.data

        sum = carry + val1 + val2

        digit = sum % 10
        # this is code of insert at tail in ans list
        temp = Node(digit)
        if anshead == None: # list empty
            anshead = temp
            ansTail = temp
        else:
            ansTail.next =  temp
            ansTail = temp
        # insertAtTail(anshead, ansTail, digit)

        carry = sum // 10

        if first != None:
            first = first.next
        
        if second != None:
            second = second.next

    return anshead
    # return anshead[0]


def reverse(head):
    if  head == None:
        return head

    curr = head
    prev = None
    next = None

    while curr != None:
        next = curr.next
        curr.next = prev
        prev = curr
        curr = next

    return prev

def Add2Number(first, second):
    # step 1 : reverse LL
    first = reverse(first)
    second = reverse(second)

    # step 2: add from left
    ans = add(first, second)

    # step 3: reverse ans list ko
    ans = reverse(ans)

    return ans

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

    def AddTwoNumber(first, second):
        first.head = Add2Number(first.head, second.head)

    def printlist(self):
        if self.head == None:
            return None
        
        temp = self.head
        while temp != None:
            print(temp.data, end=' ')
            temp = temp.next

l1 = linkedList()
l1.append(3)
l1.append(5)
l1.append(8)
l2 = linkedList()
l2.append(2)
l2.append(5)
l2.append(9)
l2.append(6)
l1.printlist()
print()
l2.printlist()
l1.AddTwoNumber(l2)
print()
l1.printlist()