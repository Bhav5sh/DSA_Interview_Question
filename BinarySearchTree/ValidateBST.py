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

    for num  in nums:
        root = insertion(root, int(num))

    return root
def inorder(root):
    # base case
    if root == None:
        return 
    
    inorder(root.left)
    print(root.data, end=' ')
    inorder(root.right)

# we have decided range for every node
def validateBinarySearchTree(root, min_Value, max_Value):
    # base case
    if root == None:
        return True
    
    print('current node', root.data)
    if root.data <= min_Value or root.data >= max_Value:
        return False
    
    leftAns = validateBinarySearchTree(root.left, min_Value, root.data)
    rightAns = validateBinarySearchTree(root.right, root.data, max_Value)

    if leftAns and rightAns:
        return True
    else:
        return False

print('enter data of bst')
nums = input().split(' ')
root = takeinput(nums)

min_Value = float('-inf')
max_Value = float('inf')
print('inorder of tree')
inorder(root)
print()
print('this tree is valid or not', validateBinarySearchTree(root, min_Value, max_Value))