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

def takeInput(nums):
    root = None

    for num in nums:
        root = insertion(root, int(num))
    
    return root

def minValue(root):
    temp = root
    while temp.left != None:
        temp = temp.left
    
    return temp 

def maxValue(root):
    temp = root
    while temp.right != None:
        temp = temp.right

    return temp

def Search(root, element):
    # base case
    if root == None:
        return None
    if root.data == element:
        return root
    
    if root.data > element:
        return Search(root.left, element)
    else:
        return Search(root.right, element)
    
def Delete(root, nodeToDelete):
    # base case
    if root == None:
        return None
    
    if root.data == nodeToDelete:
        # for 0 child
        if  root.left == None and root.right == None:
            return None
        # for 1 child 
        elif root.left != None and root.right == None:
            temp = root.left
            return temp
        elif root.left == None and root.right != None:
            temp = root.right
            return temp
        # for 2 child
        else:
            # find minimum value from right subtree
            mini = minValue(root.right)
            # copy minimun value in root.data
            root.data = mini.data
            # delete mini value
            root.right = Delete(root.right, mini.data)        
    elif root.data > nodeToDelete:
        root.left = Delete(root.left, nodeToDelete)
    else:
        root.right = Delete(root.right, nodeToDelete)
    
    return root

def inorder(root):
    # base case
    if root == None:
        return 
    
    inorder(root.left)
    print(root.data, end=' ')
    inorder(root.right)
    
print('enter data of bst')
nums = input().split(' ')

root = takeInput(nums)

inorder(root)
element = 60
root = Delete(root, element)
print()
inorder(root)