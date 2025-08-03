# Approach 4: recursive approach
def reverseList(head):
    # base case
    if  head == None or head.next == None:
        return head
    
    chootaHead = reverseList(head.next)
    head.next.next = head
    head.next = None
    return chootaHead

# Approach 3: recursive approach
# def reverseList(head, curr, prev):
#     # base case                               ????????? Dout
#     if curr == None:
#         head = prev[:]
#         return
    
#     next =  curr.next
#     reverseList(head, next, [curr])
#     curr.next = prev[0]


# Approach 2: recusive approach

# def reverseList(head, curr, prev):
#     # base case
#     if curr == None:
#         # head = prev
#         return prev
    
#     next = curr.next
#     curr.next = prev
#     return reverseList(head, next, curr)
    


# Approach 1 : iterative approach

# def reverseList(head):
#     # no element 
#     if head == None:
#         return head
    
#     # 1 Node in list
#     if head.next == None:
#         return head
    

#     # >1 node in list
#     next = None
#     prev = None
#     curr = head
#     while curr != None:
#         next = curr.next
#         curr.next = prev
#         prev = curr
#         curr = next

#     return prev
    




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
    
    def reverse(self):
        # self.head = reverseList(self.head)
        curr = self.head
        prev = [None]
        # self.head = reverseList(self.head, curr, prev)
        # reverseList(self.head, curr, prev)
        self.head = reverseList(self.head)

    def printlist(self):
        if self.head == None:
            return None
        
        temp = self.head
        while temp != None:
            print(temp.data, end=' ')
            temp = temp.next

l1 = linkedList()

l1.append(21)
l1.append(31)
l1.append(89)
l1.append(45)
l1.printlist()
l1.reverse()
print()
l1.printlist()