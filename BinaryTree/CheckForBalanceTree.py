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

def isBalance(root):
    # base case
    if root == None:
        return [True, 0]
    
    left = isBalance(root.left)
    right = isBalance(root.right)

    leftAns = left[0]
    rightAns = right[0]
    heighDifferenceAns = abs(left[1] - right[1]) <= 1

    ans = [0,0]

    if leftAns and rightAns and heighDifferenceAns:
        ans[0] = True
    else:
        ans[0] = False
    
    ans[1] = max(left[1], right[1]) + 1

    return ans


root = None
root = buildtree(root)

print('tree is balance or not', isBalance(root)[0])