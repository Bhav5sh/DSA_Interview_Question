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

def kthSmallestElement(root, k, count, smallest_value):
    # base case
    if root == None:
        return
    
    kthSmallestElement(root.left, k, count, smallest_value)
    count[0] += 1

    if count[0] == k:
        smallest_value[0] = root.data
    
    kthSmallestElement(root.right, k, count, smallest_value)

print('enter data of bst')
nums = input().split(' ')
root = takeinput(nums)

count = [0]
smallest_value = [0]

k = 5
kthSmallestElement(root, k, count, smallest_value)

print(f'{k}th smallest value of tree', smallest_value[0])

