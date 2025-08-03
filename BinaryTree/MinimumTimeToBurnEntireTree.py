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

# level order tarversal
def CreateParentMapping(root, nodeToParent, target): 

    result = None
    q = deque()
    q.append(root)

    nodeToParent[root] = None

    while q:
        node = q.popleft()

        if node.data == target:
            result = node
        
        if node.left:
            nodeToParent[node.left] = node
            q.append(node.left)
        
        if node.right:
            nodeToParent[node.right] = node
            q.append(node.right) 
    
    return result

def burnTree(root, nodeToParent, targetNode):
    # make visited map to ensure node has burned or visited 
    visited = {}
    q = deque()
    q.append(targetNode)
    visited[targetNode] = True

    time = 0
    while q:
        size = len(q)
        is_adding = False
        for i in range(size):
            front = q.popleft()

            # check left child  exist and not visited
            if front.left and not front.left in visited:
                q.append(front.left)
                visited[front.left]  = True
                is_adding = True

            # check right child exist and not visited
            if front.right and not front.right in visited:
                q.append(front.right)
                visited[front.right] = True
                is_adding = True

            # check parent exist and not visited
            if nodeToParent[front] and not nodeToParent[front] in visited:
                q.append(nodeToParent[front])
                visited[nodeToParent[front]] = True
                is_adding = True

        if is_adding:
            time += 1
    
    return time

def minTime(root, target):
    # step 1: create mapping of each node to parent node
    nodeToParent = {}

    # step 2: find target node
    targetNode = CreateParentMapping(root, nodeToParent, target)

    # step 3: start burning tree
    ans = burnTree(root, nodeToParent, targetNode)

    return ans


root = None
root = buildtree(root)

target = 6
print('minimum time to burn entire tree', minTime(root, target))