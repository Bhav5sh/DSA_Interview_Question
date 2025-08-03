from collections import deque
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
    root  = None

    for num in nums:
        root = insertion(root, int(num))

    return root


def inorderStore(root, arr):
    # base case
    if root == None:
        return
    
    inorderStore(root.left, arr)
    arr.append(root.data)
    inorderStore(root.right, arr)

def BalanceBST(arr, s, e):
    # base case
    if s > e:
        return None
    
    # create root for mid element
    mid = (s + e)//2
    root = Node(arr[mid])

    root.left = BalanceBST(arr, s, mid - 1)
    root.right = BalanceBST(arr, mid + 1, e)

    return root

def normalToBalanceBST(root):
    # step 1: store inorder
    arr = []
    inorderStore(root, arr)

    # step 2: convert into balance bst
    newRoot = BalanceBST(arr, 0, len(arr) - 1)

    return newRoot

def levelorderTraversal(newroot):
    q = deque()
    q.append(newroot)
    q.append(None)

    while q:
        size = len(q)
        for i in range(size):
            front = q.popleft()
            
            if front == None:
                print()
                if len(q) > 0:
                    q.append(None)
            else:
                print(front.data, end=' ')

                if front.left:
                    q.append(front.left)

                if front.right:
                    q.append(front.right)

print('enter data of bst')
nums = input().split(' ')
root = takeinput(nums)

newroot = normalToBalanceBST(root)

levelorderTraversal(newroot)
