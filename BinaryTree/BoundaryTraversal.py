class node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
    

def buildTree(root):
    print('enter data for node')
    data = int(input())
    root = node(data)

    if data == -1:
        return None
    
    print('insert left data of node', data)
    root.left = buildTree(root.left)
    print('insert right data of node', data)
    root.right = buildTree(root.right)

    return root

def leftPartStore(root, ans):
    # base case
    if root == None:
        return 
    
    if root.left == None and root.right == None:
        return
    
    ans.append(root.data)

    if root.left:  # left call
        leftPartStore(root.left, ans)
    else: # right call
        leftPartStore(root.right, ans)

def leafnodeStore(root, ans):
    # base case
    if root == None:
        return 
    
    leafnodeStore(root.left, ans)
    leafnodeStore(root.right, ans)

    if root.left == None and root.right == None:
        ans.append(root.data)

def rightPartStore(root, ans):
    # base case
    if root == None:
        return
    
    if root.left == None and root.right == None:
        return 
    
    if root.right:    # right call
        rightPartStore(root.right, ans)
    else:    # left call
        rightPartStore(root.left, ans)

    ans.append(root.data)

def boundaryTraversal(root):
    if root == None:
        return 
    
    ans = []
    # step 1: store root data
    ans.append(root.data)   

    # step 2: store left part of tree
    leftPartStore(root.left, ans)

    # step 3: store left nodes

    # firstly store the leaf node of left part
    leafnodeStore(root.left, ans)

    # store left nodes of right part
    leafnodeStore(root.right, ans)

    # step 4: store right part of tree in reverse oreder
    rightPartStore(root.right, ans)

    return ans

root = None
root = buildTree(root)

print('boundary traversal of tree', boundaryTraversal(root))