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

def MaxSumofNonAdjacentNodes(root):
    # base case
    if root == None:
        return [0, 0]
    
    # if root.left == None and root.right == None:
    #     return [root.data, 0]
    
    leftAns = MaxSumofNonAdjacentNodes(root.left)
    rightAns = MaxSumofNonAdjacentNodes(root.right)

    ans = [0,0]
    # find maxsum by includeing current level node
    ans[0] = root.data + leftAns[1] + rightAns[1]   # (current node + leftans ka excluding maxsum + rightans ka excluding maxsum )
    # find maxsum by exculading current level node   
    ans[1] = max(leftAns[0], leftAns[1]) + max(rightAns[0], rightAns[1])  # max(leftans ka maxsum including, leftans ka maxsum excluding) + max(rightans ka maxsum including, rightans ka maxsum excluding) 

    return ans



root = None
root = buildTree(root)

maxsum = MaxSumofNonAdjacentNodes(root)
print('maxsum of non- adjacent nodes', max(maxsum[0], maxsum[1]))

