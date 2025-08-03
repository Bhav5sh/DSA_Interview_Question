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

def findPredesessor(curr):
    # one left
    pred = curr.left
    # than move right untill right not None and not curr
    while pred.right != None and pred.right != curr:
        pred = pred.right
    
    return pred

# inorder from morris tarversal in O(1) space complexity
def morrisTraversal(root, ans):
    curr = root

    while curr != None:
        
        # left part not exist
        if curr.left == None:
            ans.append(curr.data)
            curr = curr.right
        else: # left part exist
            predecessor = findPredesessor(curr)
            
            # temp link creation
            if predecessor.right == None:
                predecessor.right = curr
                curr = curr.left
            else: # temp link removal  
                predecessor.right = None
                ans.append(curr.data)
                curr = curr.right
    

root = None
root = buildtree(root)

ans = []
morrisTraversal(root, ans)
print('inorder of tree by morris tarversal', ans)