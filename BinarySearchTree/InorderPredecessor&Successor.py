class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def insertion(root, element):
    #  base case
    if root == None:
        newNode = Node(element)
        return newNode

    if root.data > element:
        root.left  = insertion(root.left, element)
    else:
        root.right = insertion(root.right, element)
    
    return root

def takeinput(nums):
    root = None
    for num in nums:
        root = insertion(root, int(num))
    
    return root

def findInorderPredecessorrandSuccessor(root, key):
    # find key node 
    temp = root
    pred = -1
    succ = -1
    while temp.data != key:

        if temp.data > key:
            succ = temp.data
            temp = temp.left
        else:
            pred = temp.data
            temp = temp.right

    # pred and succ

    # pred
    leftTree = temp.left

    while leftTree != None:
        pred = leftTree.data
        leftTree = leftTree.right   
    
    # succ
    rightTree = temp.right

    while rightTree != None:
        succ = rightTree.data
        rightTree = rightTree.left

    return [pred, succ]


print('enter data of bst')
nums = input().split(' ')

root = takeinput(nums)

key = 4
ans = findInorderPredecessorrandSuccessor(root, key)

print('pred and succ of tree', ans[0], ans[1])



