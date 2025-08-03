# this fuction do reverse list from middle -> next 
# T.C => O(N)
def reverse(head):
    curr = head
    prev = None
    next = None

    while curr != None:
        next = curr.next
        curr.next = prev
        prev = curr
        curr = next
    
    return prev

# this function get mid of given ll
# T.C => O(N/2) -> O(N)
def getMid(head):
    slow =  head
    fast = head.next

    while fast != None and fast.next != None:
        fast = fast.next.next
        slow = slow.next

    return slow

def isPalidrome(head):
    # it find middle 
    middle = getMid(head)

    # it do revese form middle -> next 
    temp = middle.next
    middle.next = reverse(temp)

    head1 = head
    head2 = middle.next

    # it compare both half list data to check palidome or not  
    while head2 != None:
        if head1.data != head2.data:
            return False
        
        head1 = head1.next
        head2 = head2.next

    # again reverse for initally state of given ll
    temp = middle.next
    middle.next = reverse(temp)
    
    return True



# check ll is palidorome or not , approach create array and copy element in arr and write logic to check
# array is palidrome or not

# def CheckPalidrome(arr):
#     n = len(arr)
#     i = 0
#     j = n-1

#     while i<=j:
#         if arr[i] != arr[j]:
#             return False
#         i+=1
#         j-=1
    
#     return True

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
    
    # def isPalidromeOrNot(self):
    #     arr = []
    #     temp = self.head
    #     while temp != None:
    #         arr.append(temp.data)
    #         temp = temp.next

    #     if CheckPalidrome(arr):
    #         print('list is palidrome')
    #     else:
    #         print('list is not palidrome')

    def isPalidromeOrNot(self):
        if isPalidrome(self.head):
            print('list is palidrome')
        else:
            print('list is not palidrome')

    def printlist(self):
        if self.head == None:
            return None
        
        temp = self.head
        while temp != None:
            print(temp.data, end=' ')
            temp = temp.next

l2 = linkedList()
l2.append(10)
l2.append(2)
l2.append(3)
l2.append(4)
l2.append(4)
l2.append(3)
l2.append(2)
l2.append(1)
l2.printlist()
print()
l2.isPalidromeOrNot()