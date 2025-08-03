from collections import deque
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def bulidtree(root):
    print('enter data of node')
    data = int(input())
    root = Node(data)

    if data == -1:
        return None
        
    print('insert left data of node', data)
    root.left = bulidtree(root.left)
    print('insert right data of node', data)
    root.right = bulidtree(root.right)

    return root

def bottomView(root, hd, ans):
    q = deque()
    q.append((root, hd))
    hdTonode = {}

    while q:
        node, hd  = q.popleft()

        # insert data for for all hd and data for a hd is bottom node data
        hdTonode[hd] = node.data

        if node.left:
            q.append((node.left, hd - 1))
        
        if node.right:
            q.append((node.right, hd + 1))

    for hd, num in sorted(hdTonode.items()):
        ans.append(num)

    return ans

root = None
root = bulidtree(root)
hd = 0
ans = []
print('bottom view of tree', bottomView(root, hd, ans))