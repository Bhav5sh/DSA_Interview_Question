class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def createBinarySearchTree(preorder, i, min_value, max_value):
    # base case
    if i[0] >= len(preorder):
        return None

    if preorder[i[0]] <= min_value or  preorder[i[0]] >= max_value:
        return None

    root = Node(preorder[i[0]])
    i[0] += 1
    root.left = createBinarySearchTree(preorder, i, min_value, root.data)
    root.right = createBinarySearchTree(preorder, i, root.data, max_value)

    return root

def inorder(root):
    # base case
    if root == None:
        return None
    
    inorder(root.left)
    print(root.data, end=' ')
    inorder(root.right)

preorder = [20,10,5,15,13,35,30,42]
min_value = float('-inf')
max_value = float('inf')
i = [0]
root = createBinarySearchTree(preorder, i, min_value, max_value)

inorder(root)