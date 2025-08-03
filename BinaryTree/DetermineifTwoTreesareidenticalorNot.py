class node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def buildtree(root):
    print('enter data for node')
    data = int(input())
    root = node(data)

    if data == -1:
        return None
    
    print('insert left data of node', data)
    root.left = buildtree(root.left)
    print('insert right data of node', data)
    root.right = buildtree(root.right)

    return root

def isidentical(root1, root2):
    # base case
    if root1 == None and root2 == None:
        return True
    if root1 == None and root2 != None:
        return False
    if root1 != None and root2 == None:
        return False

    left = isidentical(root1.left, root2.left)
    right = isidentical(root1.right, root2.right)

    currNodeisidentical = False
    if root1.data == root2.data:
        currNodeisidentical = True

    if left and right and currNodeisidentical:
        return True
    else:
        return False
    

root1 = None
print('build Tree1')
root1 = buildtree(root1)

root2 = None
print('build Tree2')
root2 = buildtree(root2)

print('tree1 and tree2 is identical or not', isidentical(root1, root2))