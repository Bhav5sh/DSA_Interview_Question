# def inserAtTail(Tail, curr):
#     Tail[0].next = curr
#     Tail[0] = curr
# sort without data copy in actual ll, by link changes
def sort(head):
    ZeroHead = Node(-1)
    ZeroTail = ZeroHead
    OneHead = Node(-1)
    OneTail = OneHead
    TwoHead = Node(-1)
    TwoTail = TwoHead
    curr = head
    # create 3 seprate list one for 0s,one for 1s,one for 2s 
    while curr != None:
        if curr.data == 0:
            ZeroTail.next = curr
            ZeroTail = curr
        elif curr.data == 1:
            OneTail.next =  curr
            OneTail = curr
        elif curr.data == 2:
            TwoTail.next = curr
            TwoTail = curr 

        curr = curr.next

    # merge 3 sublist
    if OneHead.next != None:   # 1s list is not empty
        ZeroTail.next = OneHead.next
    else: # 1s list is empty
        ZeroTail.next = TwoHead.next
    
    OneTail.next = TwoHead.next
    TwoTail.next = None

    head = ZeroHead.next
    return head


# sort 0's, 1's, 2's -> approach count 0's, 1's, 2's than copy 0, 1 and 2 respectivly in give ll
# in short by data replaceing.  

# def sort(head):
#     ZeroCount = 0
#     OneCount = 0
#     TwoCount = 0
#     temp = head
#     while temp != None:
#         if temp.data == 0:
#             ZeroCount += 1
#         elif temp.data == 1:
#             OneCount += 1
#         elif  temp.data == 2:
#             TwoCount += 1

#         temp = temp.next

#     curr = head
#     while curr != None:
#         if ZeroCount != 0:
#             curr.data = 0
#             ZeroCount -= 1
#         elif OneCount != 0:
#             curr.data = 1
#             OneCount -= 1
#         elif TwoCount != 0:
#             curr.data = 2
#             TwoCount -=1
#         curr = curr.next

#     return head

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

    def sortList(self):
        self.head = sort(self.head)

    def printlist(self):
        if self.head == None:
            return None
        
        temp = self.head
        while temp != None:
            print(temp.data, end=' ')
            temp = temp.next



l2 = linkedList()
l2.append(1)
l2.append(0)
l2.append(2)
l2.append(0)
l2.append(1)
l2.append(1)
l2.append(0)
l2.append(2)
l2.append(0)
l2.printlist()
l2.sortList()
print()
l2.printlist()