from collections import defaultdict , deque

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
def topView(root, hd, ans):
    q = deque()
    q.append((root, hd))
    hdToNode ={}       # map(hd : node) 
    while q:
        node, hd = q.popleft()

        # if a node for a particular horizontal distance already insert into hdtonode map then we discard other nodes for same horizontal distance  
        if hd not in hdToNode:
            hdToNode[hd] = node.data

        if node.left:
            q.append((node.left, hd - 1))
        
        if node.right:
            q.append((node.right, hd + 1))

    # we store nodes in sorted order of horizontal distance
    for hd, num in sorted(hdToNode.items()):
        ans.append(num)
    
    return ans

root = None
root = buildtree(root)
hd = 0
ans = []
print('top view of tree', topView(root, hd, ans))