class Node:
    def __init__(self, data):
        self.data = data
        self.left =  None
        self.right = None
    

def buildTree(root):
    print('Enter data of node')
    data = int(input())
    root = Node(data)
    
    if data == -1:
        return None
    
    print('insert left data of node', data)
    root.left = buildTree(root.left)
    print('insert right data of node', data)
    root.right = buildTree(root.right)

    return root

def heightofTree(root):
    # base case
    if root == None:
        return 0
    
    leftAns = heightofTree(root.left)
    rightAns = heightofTree(root.right)

    ans = max(leftAns, rightAns) + 1
    return  ans

root = None
root = buildTree(root)

print('Height of tree', heightofTree(root))