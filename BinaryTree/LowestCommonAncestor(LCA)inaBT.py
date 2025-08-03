class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def buildtree(root):
    print('enter data of node')
    data = int(input())
    root = Node(data)
    if data == -1:
        return None
    
    print('insert left data of node', data)
    root.left = buildtree(root.left)
    print('insert right data of node', data)
    root.right = buildtree(root.right)

    return root


def LCAofBinaryTree(root, n1, n2):
    # base case
    if root == None:
        return None
    
    if root.data == n1 or root.data == n2:
        return root
    
    leftAns = LCAofBinaryTree(root.left, n1, n2)
    rightAns = LCAofBinaryTree(root.right, n1, n2)

    if leftAns == None and rightAns == None:
        return None
    elif leftAns != None and rightAns == None:
        return leftAns
    elif leftAns == None and rightAns != None:
        return rightAns
    else:    # leftAns != None and rightAns != None
        return root
    


root = None
root = buildtree(root)

n1 = 8 
n2 = 27
lca = LCAofBinaryTree(root, n1, n2)
print(f'LCA of {n1} and {n2}', lca.data)
