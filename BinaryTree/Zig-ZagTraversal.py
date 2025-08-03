from collections import deque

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

# level order traversal
def zig_zag_traversal(root):
    if root == None:
        return []
    
    q = deque()
    q.append(root)

    result = []
    leftToright = True

    while q:
        size = len(q)
        ans = [0]*size

        for i in range(size):
            node = q.popleft()

            if leftToright:   # data store in temp array in normal oder
                ans[i] = node.data
            else:    # data store in temp array in reverse oredr
                ans[size -1 - i] = node.data
            
            if node.left:
                q.append(node.left)
            
            if node.right:
                q.append(node.right)

        # direction change
        leftToright = not leftToright

        for num in ans:
            result.append(num)

    return result


root = None
root = buildtree(root)

print('zig-zag traversal', zig_zag_traversal(root))
