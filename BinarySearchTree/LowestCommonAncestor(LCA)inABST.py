class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def insertion(root, element):
    # base case
    if root == None:
        newNode = Node(element)
        return newNode

    if root.data > element:
        root.left = insertion(root.left, element)
    else:
        root.right = insertion(root.right, element)

    return root

def takeinput(nums):
    root = None
    for num in nums:
        root = insertion(root, int(num))
    
    return root

def LCA(root, p, q):
    # iteratively
    
    while root != None:

        if root.data < p and root.data < q:
            root = root.right
        elif root.data > p and root.data > q:
            root = root.left
        else:
            return root
    
    return -1

    # recurively
    # base case
    # if root == None:
    #     return None

    # if root.data > p and root.data > q:
    #     return LCA(root.left, p, q)

    # if root.data < p and root.data < q:
    #     return LCA(root.right, p, q)
    
    # return root

print('enter data of tree')
nums = input().split(' ')
root = takeinput(nums)

p = 11
q = 15

ans = LCA(root, p, q)
print('lca of tree', ans.data)
