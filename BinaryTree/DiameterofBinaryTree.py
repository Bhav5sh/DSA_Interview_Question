class node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def buildtree(root):
    print('Enter data for node')
    data = int(input())
    root = node(data)

    if data == -1:
        return None
    
    print('insert left data of node', data)
    root.left =  buildtree(root.left)
    print('insert right data of node', data)
    root.right = buildtree(root.right)

    return root


def diameterofTree(root):
    # base case
    if root == None:
        return [0, 0]        #(diameter, height)
    
    leftAns = diameterofTree(root.left)
    rightAns = diameterofTree(root.right)

    op1 = leftAns[0]                      # left ke first --> diameter of left
    op2 = rightAns[0]                     # right ke first --> diameter of right
    op3 = leftAns[1] + rightAns[1] + 1    # left ke second -> left ke height  and right ke second -> right ke height


    ans = [0,0]
    ans[0] = max(op1, op2, op3)
    ans[1] = max(leftAns[1], rightAns[1]) + 1

    return ans


root = None
root = buildtree(root)

print('diameter of tree', diameterofTree(root)[0])
