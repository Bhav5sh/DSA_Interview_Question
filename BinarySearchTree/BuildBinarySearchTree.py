class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def InsertioninBST(root, Element):
    # base case
    if root == None:
        newNode = Node(Element) 
        return newNode
    
    if root.data > Element:
        root.left = InsertioninBST(root.left, Element)
    else:
        root.right = InsertioninBST(root.right, Element)
    
    return root

def takeInput(nums):
    root = None
    for num in nums: 
        root = InsertioninBST(root, int(num))

    return root

# inorder of binary search tree is sorted order 
def inorder(root):
    # base case
    if root == None:
        return 

    inorder(root.left)
    print(root.data, end=' ')
    inorder(root.right) 

def searchOnBST(root, element):
    # base case
    if root == None:
        return False
    
    if root.data == element:
        return True

    if root.data > element:
        return searchOnBST(root.left, element)
    else:
        return searchOnBST(root.right, element)

print('Enter data of BST')
nums = input().split(' ')
root = takeInput(nums)

print('inorder of bst')
inorder(root)
print()
data = 25
if searchOnBST(root, data):
    print(f'{data} is present in bst')
else:
    print(f'{data} is not persent in bst')
