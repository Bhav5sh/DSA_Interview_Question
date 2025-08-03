def Merge(left, right):
    if left == None:
        return right

    if right == None:
        return left
    
    ans = Node(-1)   # dummy node for mergeing left and right halves
    temp = ans

    while left != None and right != None:
        if left.data < right.data:
            temp.next = left
            temp = left
            left = left.next
        else:
            temp.next = right
            temp = right
            right = right.next

    
    while left != None:
        temp.next = left
        temp = left
        left = left.next

    while right != None:
        temp.next = right
        temp = right
        right = right.next
    
    ans = ans.next
    return ans


def findMid(head):
    slow = head 
    fast = head.next
     
    while fast != None and fast.next != None:
        fast = fast.next.next
        slow = slow.next

    return slow

def MergeSort(head):
    # base case 
    if head == None or head.next == None:
        return head
    
    # break into left and right halves , using mid pointer
    mid = findMid(head)
    left = head
    right =  mid.next
    mid.next = None

    # recusively call for sort both left/ right halves 
    left = MergeSort(left)
    right = MergeSort(right)

    # merge both left and right halve
    result = Merge(left, right)

    # return merge list  
    return result
# T.C = O(NLog n)
# S.C = O(Log n)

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
        while temp.next != None:
            temp = temp.next

        temp.next =  n

    def MergeSortinLL(self):
        self.head = MergeSort(self.head)

    def printlist(self):
        if self.head == None:
            return None
        
        temp = self.head
        while temp != None:
            print(temp.data, end=' ')
            temp = temp.next

l1 = linkedList()
l1.append(2)
l1.append(5)
l1.append(11)
l1.append(3)
l1.append(9)
l1.append(7)
l1.printlist()
print()
l1.MergeSortinLL()
l1.printlist()