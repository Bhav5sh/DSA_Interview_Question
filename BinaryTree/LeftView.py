class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def buildtree(root):
    print('enter data for node')
    data = int(input())
    root = Node(data)

    if data == -1:
        return None

    print('insert left data of node', data)
    root.left = buildtree(root.left)
    print('insert right data of node', data)
    root.right = buildtree(root.right)

    return root

def leftView(root, ans,  level):
    # base case
    if root == None:
        return
    
    # you entered into new level
    if  level == len(ans):
        ans.append(root.data)
    
    leftView(root.left, ans, level + 1)
    leftView(root.right, ans, level + 1)

    
root = None
root = buildtree(root)

ans = []
level = 0
leftView(root, ans, level)
print('left view of tree', ans)