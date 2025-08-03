import heapq
# arr = [100, 90, 80, 70, 60, 50, 40, 30, 20, 10, None, None, None, None]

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
    print('right right data of node', data)
    root.right = buildBinaryTree(root.right)

    return root

root = None
print('build binary tree')
root = buildBinaryTree(root)

def countnodes(root, Totalcnt):
    # base case
    if root == None:
        return
    
    countnodes(root.left, Totalcnt)
    countnodes(root.right, Totalcnt)
    Totalcnt[0] += 1

def isCBT(root, i, totalcnt):   # assume 0 - based indexing
    # base case
    if root == None:
        return True
    if i >= totalcnt:
        return False
    else:
        left = isCBT(root.left, 2 * i + 1, totalcnt)
        right = isCBT(root.right, 2 * i + 2, totalcnt)

        return left and right
     
def isMaxOrder(root):
    # base case
    if root == None:
        return True
    
    # for leaf node
    if root.left == None and root.right == None:
        return True
    elif root.right == None:    # left child exist
        left = isMaxOrder(root.left)
        return left and root.data > root.left.data 
    else:   # both child exist
        left = isMaxOrder(root.left)
        right = isMaxOrder(root.right)
        return left and right and root.data > root.left.data and root.data > root.right.data

def isBtHeap(root):
    # step 1: count total node
    Totalcnt = [0]
    countnodes(root, Totalcnt) 
    print('total nodes', Totalcnt[0])
    # step 2: check complete binary tree and maxorder follow
    if isCBT(root, 0, Totalcnt[0]) and isMaxOrder(root):
        return True
    return False

if isBtHeap(root):
    print('yes binary tree is heap')
else:
    print('binary tree not heap')