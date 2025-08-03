class Node:
    def __init__(self, data):
        self.data =  data
        self.left = None
        self.right = None

def insertion(root, element):
    #  base case
    if root == None:
        newNode  = Node(element)
        return newNode
    
    if root.data > element:
        root.left = insertion(root.left, element)
    else:
        root.right = insertion(root.right, element)
    
    return root

def takeinput(nums):
    root = None
    for num in nums:
        root = insertion(root, int(num))

    return root

def inorderStore(root, arr):
    # base case
    if root == None:
        return 
    
    inorderStore(root.left, arr)
    arr.append(root.data)
    inorderStore(root.right, arr)
    
def flattenIntoSortedLL(root):
    # step 1: store inorder   SC --> O(N)
    arr = []
    inorderStore(root, arr)
    
    head = None
    tail = None

    for i in range(len(arr)):
        newNode = Node(arr[i])      # SC -> O(N)

        if head == None:
            head = newNode
            tail = newNode
        else:  # insert at tail
            tail.right = newNode
            tail = newNode

    return head

def printLinkedList(head):
    temp = head

    while temp != None:
        print(temp.data, end=' ')
        temp = temp.right
        
print('enter data of bst')
nums = input().split(' ')

root = takeinput(nums)

head = flattenIntoSortedLL(root)

printLinkedList(head)