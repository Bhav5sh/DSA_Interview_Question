class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def buildtree(root):
    print('enter data oof node')
    data = int(input())
    root = Node(data)

    if  data == -1:
        return None
    
    print('insert left data of node', data)
    root.left = buildtree(root.left)
    print('insert right data of node', data)
    root.right = buildtree(root.right)

    return root

def sumofLongestBloodLine(root, sumCalculate, maxsum, path, maxpath):
    # base case
    if root == None:
        return
    
    if root.left == None and root.right == None:
        path += 1
        sumCalculate += root.data
        if path > maxPath[0]:
            maxPath[0] = path
            maxSum[0] = sumCalculate
        elif path == maxPath[0]:
            maxSum[0] = max(maxSum[0], sumCalculate)
        
        return 
    
    sumCalculate += root.data
    path += 1
    sumofLongestBloodLine(root.left, sumCalculate, maxsum, path, maxpath)
    sumofLongestBloodLine(root.right, sumCalculate, maxsum, path, maxpath)


root = None
root = buildtree(root)

sumCalculate = 0
maxSum =  [0]
path  = 0
maxPath = [0]

sumofLongestBloodLine(root, sumCalculate, maxSum, path, maxPath)
print('sum of longest path from root to left node', maxSum[0], maxPath[0])