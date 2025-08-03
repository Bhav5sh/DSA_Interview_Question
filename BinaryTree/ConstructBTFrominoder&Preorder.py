class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def CreateMapping(inorder, nodeToIndex, n):
    for i in range(n):
        nodeToIndex[inorder[i]] = i

# def findPoitionofroot(arr, data, n):
#     for i in range(n):
#         if arr[i] == data:
#             return i 

def ConstructBinaryTree(inorder, preorder, index, inorderStart, inorderEnd, n, nodeToIndex):
    # base case
    if index[0] >= n or inorderStart > inorderEnd:
        return None
    
    # step 1: make root node with data in index of preorder
    data = preorder[index[0]]
    # index update
    index[0] += 1
    root = Node(data)

    # step 2: find position of root element in inorder
    pos = nodeToIndex[data]  
    # pos = findPoitionofroot(inorder, data, n)
    
    # step 3: recurive call
    # make left subtree from 0 to (pos - 1) 
    root.left = ConstructBinaryTree(inorder, preorder, index, inorderStart, pos - 1, n, nodeToIndex)
    # make left subtree from (pos + 1) to end
    root.right = ConstructBinaryTree(inorder, preorder, index, pos + 1, inorderEnd, n, nodeToIndex)

    return root

def postorder(root):
    # base case
    if root == None:
        return
    
    postorder(root.left)
    postorder(root.right)

    print(root.data, end=' ')

inorder =  [3,1,4,0,5,2]
preorder = [0,1,3,4,2,5]
# s = 0
# e = len(inorder)
root = None
preorderIndex = [0]
n = len(inorder)
nodeToIndex = {}
CreateMapping(inorder, nodeToIndex, n)

root = ConstructBinaryTree(inorder, preorder, preorderIndex, 0, n-1, n, nodeToIndex)

postorder(root)