class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def BuildTree(root):
    print('Enter data of node')
    data = int(input())
    root = Node(data)

    if data == -1:
        return None

    print('insert left data of node', data)
    root.left = BuildTree(root.left)
    print('insert right data of node', data)
    root.right = BuildTree(root.right)

    return root


def CountLeafNodes(root, count):
    if root == None:
        return
    
    # L
    CountLeafNodes(root.left, count)

    if root.left == None and root.right == None:
        count[0] += 1
    # print(root.data, end=' ')

    # R
    CountLeafNodes(root.right, count)

root = None
root = BuildTree(root)

count = [0]
CountLeafNodes(root, count)

print(count)