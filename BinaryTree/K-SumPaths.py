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

def countPathsof_K_Sum(root, path, count, k):
    # base case
    if root == None:
        return 
    
    path.append(root.data)

    pathSum = 0
    for i in range(len(path) -1, -1, -1):
        pathSum += path[i]
        if pathSum == k:
            count[0] += 1
            break

    countPathsof_K_Sum(root.left, path, count, k)
    countPathsof_K_Sum(root.right, path, count, k)

    path.pop()

    
root = None
root = buildTree(root)

path = []
count = [0]
k = 5
countPathsof_K_Sum(root, path, count, k)
print('how many paths exists in tree that makes k sum', count[0])
