class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def buildTree(root):
    print('enter data for node')
    data = int(input())
    root = Node(data)

    if data == -1:
        return None
    
    print('insert left data of node', data)
    root.left = buildTree(root.left)
    print('insert right data of node', data)
    root.right = buildTree(root.right)

    return root

def rightView(root, ans , level):
    # base case
    if root == None:
        return
    
    # you entered into new level
    if level == len(ans):
        ans.append(root.data)

    rightView(root.right, ans, level + 1)
    rightView(root.left, ans, level + 1)


root = None
root = buildTree(root)

ans = []
level = 0
rightView(root, ans , level)

print('right vuew of tree', ans)