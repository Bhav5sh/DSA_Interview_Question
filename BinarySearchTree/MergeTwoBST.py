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
        root.right =  insertion(root.right, element)
    
    return root

def takeinput(nums):
    root = None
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

def merge(arr1, arr2):
    m = len(arr1)
    n = len(arr2)
    arr = [0]*(m + n)
    i = 0
    j = 0
    k = 0

    while i < len(arr1) and j < len(arr2):
        if arr1[i] < arr2[j]:
            arr[k] = arr1[i]
            i += 1
        else:
            arr[k] = arr2[j]
            j += 1
        
        k += 1
    
    while i < len(arr1):
        arr[k] = arr1[i]
        i += 1
        k += 1
    
    while j < len(arr2):
        arr[k] = arr2[j]
        j += 1
        k += 1

    return arr

def inorderToBST(arr, s, e):
    if s > e:
        return None
    
    mid = (s + e)//2
    root = Node(arr[mid])

    root.left = inorderToBST(arr, s, mid - 1)

    root.right =  inorderToBST(arr, mid + 1, e)

    return root
         
def mergeTwoBST(root1, root2):
    # step 1: store inorder of both bst
    arr1 = []
    inorderStore(root1, arr1)

    arr2 = []
    inorderStore(root2, arr2)

    # step 2: merge two sorted array
    arr = merge(arr1, arr2)
    # print(arr)
    # step 3: convert merged inorder to bst
    root =  inorderToBST(arr, 0, len(arr) - 1)

    return root

print('enter data of bst1')
nums1 = input().split(' ')
root1 = takeinput(nums1)

print('enter data of bst2')
nums2 = input().split(' ')
root2 = takeinput(nums2)
# T.C -> O(m + n)
# S.C -> O(m + n)
root = mergeTwoBST(root1, root2)

arr = []
inorderStore(root, arr)
print(arr)
# 50 40 60 70
# 55 45 65 47 35
