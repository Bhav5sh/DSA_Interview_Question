class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def buildTree(root):
    print('enter data of node')
    data = int(input())
    root = Node(data)

    if data == -1:
        return None
    
    print('insert left data of node', data)
    root.left = buildTree(root.left)
    print('insert right data of node', data)
    root.right = buildTree(root.right)

    return root

def kthAncestorofTree(root, n, k):
    # base case
    if root == None:
        return None
    
    if root.data == n:
        return root
    
    leftAns = kthAncestorofTree(root.left, n, k)
    rightAns = kthAncestorofTree(root.right, n, k)

    if leftAns != None and rightAns == None:
        k[0] -= 1
        if k[0] <= 0:   # if k == 0 , means kth ancestor is found then we have to return this ancestor
            k[0] = float('inf')
            return root
        
        return leftAns
    elif leftAns == None and rightAns != None:
        k[0] -= 1
        if k[0] <= 0:   
            k[0] = float('inf')
            return root
        
        return rightAns
    
    return None
    


root = None
root = buildTree(root)

k = [5]    # pass k value as a refrence
n = 4
ans = kthAncestorofTree(root, n, k)

if root == None or ans.data == n:    # if tree not exists or kth ancestor of n not exits then we can't give ans 
    print('kth ancestor not exists',-1 )
else:
    print('kth ancestor is', ans.data)
