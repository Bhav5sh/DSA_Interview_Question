class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def CreateMapping(inorder, nodeToIndex, n):
    for i in range(n):
        nodeToIndex[inorder[i]] = i

# def findPosition(arr, element, n):
#     for i in range(n):
#         if arr[i] == element:
#             return i

def ConstructBinaryTree(inorder, postorder, index, inorderStart, inorderEnd, n, nodeToIndex):
    # base case
    if index[0] < 0 or inorderStart > inorderEnd:
        return None
    
    # step 1: make root node with data in index of postorder
    element = postorder[index[0]]
    # index update
    index[0] -= 1
    root = Node(element)

    # step 2: find position of root element in inorder
    position = nodeToIndex[element]
    # position = findPosition(inorder, element, n)

    # step 3: recursive call

    # first build right subtree 
    root.right = ConstructBinaryTree(inorder, postorder, index, position + 1, inorderEnd, n, nodeToIndex)

    # than build left subtree
    root.left = ConstructBinaryTree(inorder, postorder, index, inorderStart, position - 1, n, nodeToIndex)

    return root

def preorder(root):
    # base case
    if root == None:
        return
    
    preorder(root.left)
    print(root.data, end=' ')
    preorder(root.right)


inorder = [4,8,2,5,1,6,3,7]
postorder = [8,4,5,2,6,7,3,1]
n = len(inorder)
postorderIndex = [n - 1] 
nodeToIndex = {}
CreateMapping(inorder, nodeToIndex, n)

root = ConstructBinaryTree(inorder, postorder, postorderIndex, 0, n - 1, n, nodeToIndex)

preorder(root)