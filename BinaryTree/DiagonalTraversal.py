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

root = None
root = buildtree(root)

