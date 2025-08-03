class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right =  None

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

def NumberofNodesinBST(root, n):
    # base case
    if root == None:
        return 
    
    NumberofNodesinBST(root.left, n)
    n[0] += 1
    NumberofNodesinBST(root.right, n)

def kthSmallestElement(root, k, count, largest_value):
    # base case
    if root == None:
        return
    
    kthSmallestElement(root.left, k, count, largest_value)
    count[0] += 1
    if count[0] == k:
        largest_value[0] = root.data

    kthSmallestElement(root.right, k, count, largest_value)

print('enter data of bst')
nums = input().split(' ')
root = takeinput(nums)

# kth largest element 
k = 4
n = [0]
NumberofNodesinBST(root, n)
# convert into (n-k+1)th smallest elemnt
newK = n[0] - k + 1

count = [0]
largest_value = [0]
kthSmallestElement(root, newK, count, largest_value)

print(f'{k}th largest element of tree', largest_value[0])