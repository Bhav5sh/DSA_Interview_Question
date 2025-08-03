class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def insertion(root, data):
    # base case
    if root == None:
        newNode = Node(data)
        return newNode
    
    if root.data > data:
        root.left = insertion(root.left, data)
    else:
        root.right = insertion(root.right, data)
    
    return root


def takeinput(nums):
    root = None
    for num in nums:
        root = insertion(root, num)

    return root

print('enter data of tree')
nums = list(map(int, input().split(' ')))
root = takeinput(nums)

def inorderStore(root, inorder):
    # base case
    if root == None:
        return
    
    inorderStore(root.left, inorder)
    inorder.append(root.data)
    inorderStore(root.right, inorder)

def fillPreorder(root, inorder, index):
    # base case
    if root == None:
        return
    
    root.data = inorder[index[0]]
    index[0] += 1
    fillPreorder(root.left, inorder, index)
    fillPreorder(root.right, inorder, index)

def convertBSTtoMinHeap(root):
    # step 1: store inorder
    inorder = []
    inorderStore(root, inorder)

    # step 2: populate data in tree as preorder using inorder
    
    index = [0]
    fillPreorder(root, inorder, index)

    return root

root = convertBSTtoMinHeap(root)

def countNodes(root, n):
    # base case
    if root == None:
        return 

    countNodes(root.left, n)
    countNodes(root.right, n)
    n[0] += 1

def storeHeapinArr(root, arr, i):
    # base case
    if root == None:
        return
    
    print('index', i)
    print('data', root.data)
    arr[i] = root.data
    storeHeapinArr(root.left, arr, 2 * i + 1)
    storeHeapinArr(root.right, arr, 2 * i + 2)
    
n = [0]
countNodes(root, n)
print('nodes, count', n[0])
arr = [0]*n[0]
# index = [0]
storeHeapinArr(root, arr, 0)

print('printing heap elaments')
for num in arr:
    print(num, end=' ')