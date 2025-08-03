class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def buildBinaryTree(root):
    print('enter data of node')
    data = int(input())
    root = Node(data)

    if data == -1:
        return None
    
    print('insert left data of node', data)
    root.left = buildBinaryTree(root.left)
    print('insert right data of node', data)
    root.right = buildBinaryTree(root.right)

    return root

class info:
    def __init__(self):
        self.maxi = 0
        self.mini = 0
        self.isBST = True
        self.size = 0

def largestBSTinBinaryTree(root, max_size):
    # base case
    if root.left == None and root.right == None:
        validate_info = info()

        validate_info.maxi = root.data
        validate_info.mini = root.data
        validate_info.isBST = True
        validate_info.size = 1 

        return validate_info
    
    left = largestBSTinBinaryTree(root.left, max_size)
    right = largestBSTinBinaryTree(root.right, max_size)
    
    # check condition for current node
    condition = left.maxi < root.data < right.mini
    
    print('left info', left.isBST, left.maxi, left.mini, left.size)
    print('right info', right.isBST, right.maxi, right.mini, right.size)
    
    current_info = info()

    current_info.maxi = max(root.data, right.maxi)
    current_info.mini = min(root.data, left.mini)
    current_info.size = left.size + right.size + 1

    if left.isBST and right.isBST and condition:
        max_size[0] = max(max_size[0], current_info.size)
        current_info.isBST = True
    else:
        current_info.isBST = False
    
    return current_info


root = None
root = buildBinaryTree(root)


max_size = [0]
tree_info = largestBSTinBinaryTree(root, max_size)

print('size of largest bst', max_size[0])