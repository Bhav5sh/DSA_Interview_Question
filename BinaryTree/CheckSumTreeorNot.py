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

def isSumTree(root):
    # base case
    if root == None:
        return [True, 0]   #(issumtree, sum)
    
    # for leaf node
    if root.left == None and root.right == None:
        return [True, root.data]
    
    left = isSumTree(root.left)
    # print('left,', left)
    right = isSumTree(root.right)
    # print('right', right)
    leftAns = left[0]
    rightAns = right[0]
    leftSum = left[1]
    rightSum = right[1]

    conditon = root.data == leftSum + rightSum

    ans = [0,0]

    if leftAns and rightAns and conditon:
        ans[0] = True
    else:
        ans[0] = False
    
    ans[1] = leftSum + rightSum + root.data
    print('ans', ans)
    return ans

root = None
root = buildtree(root)

print('sum tree or not',isSumTree(root)[0])