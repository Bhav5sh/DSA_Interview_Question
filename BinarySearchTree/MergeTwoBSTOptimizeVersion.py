class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
    
def insertion(root, element):
    # base case
    if root == None:
        newNode = Node(element)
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

def convertBSTIntoLL(root, head):
    # base case
    if root == None:
        return None
    
    # convert right part into LL
    convertBSTIntoLL(root.right, head)
    
    # add root in LL
    root.right = head[0]
    if head[0] != None:  # right part exist
        head[0].left = root

    head[0] = root
    
    # convert left part into LL
    convertBSTIntoLL(root.left, head)
    # print(head[0].data)

def merge(head1, head2):

    head = None
    tail = None

    while head1 != None and head2 != None:
        # print('head1', head1.data)
        # print('head2', head2.data)
        if head1.data < head2.data:
            if head == None:
                head = head1
            else: # insert at tail
                tail.right = head1

            tail = head1
            head1 = head1.right
        else:
            if head == None:
                head = head2
            else: # insert at tail
                tail.right = head2

            tail = head2
            head2 = head2.right

    while head1 != None:
        tail.right = head1
        tail = head1
        head1 = head1.right
    
    while head2 != None:
        tail.right = head2
        tail = head2
        head2 = head2.right
        
    return head

def CountNodes(head):
    temp = head[0]
    count = 0
    print('from count')
    while temp != None:
        print(temp.data, end=' ')
        count += 1
        temp = temp.right
    
    return count

def SortedLLToBST(head, n):
    # base case
    if n <= 0 or head[0] == None:
        return None
    
    # first build n/2 left tree
    leftTree = SortedLLToBST(head, n//2)

    # create root node for head
    root = head[0]
    root.left = leftTree        # add left tree in left of root

    # move head to next
    head[0] = head[0].right
    
    # create right tree for n - n/2 - 1 and add right of root
    root.right = SortedLLToBST(head, n - n//2 - 1)

    return root

def mergeTwoBST(root1, root2):
    # step 1: convert bst into soretd LL (inplace)
    head1 = [None]
    convertBSTIntoLL(root1, head1)

    head2 = [None]
    convertBSTIntoLL(root2, head2)

    # step 2: merge two soretd LL
    head = [None]
    head[0] = merge(head1[0], head2[0])

    # step 3: convert merged sorted LL into Balanceed BST
    n = CountNodes(head)
    # print('size of merge bst', n)
    root = SortedLLToBST(head, n)

    return root

def inorder(root):
    # base case
    if root == None:
        return
    
    inorder(root.left)
    print(root.data, end=' ')
    inorder(root.right)

print('enter data of bst1')
nums1 = input().split(' ') 
root1 = takeinput(nums1)

print('enter data of bst2')
nums2 = input().split(' ')
root2 = takeinput(nums2)

root = mergeTwoBST(root1, root2)

print('validate by inorder')
inorder(root)