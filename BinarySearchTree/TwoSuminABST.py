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
    
def inorder(root, inorderStore):
    # base case
    if root == None:
        return 
    
    inorder(root.left, inorderStore)
    inorderStore.append(root.data)
    inorder(root.right, inorderStore)

def isTwoSum(root, target):
    # step 1: inorder store 
    inorderStore = []
    inorder(root, inorderStore)

    # apply 2 pointer approach
    i = 0
    j = len(inorderStore) - 1

    while i < j:
        sum = inorderStore[i] + inorderStore[j]
        if sum == target:
            return True
        
        if sum > target:
            j -= 1
        
        if sum < target:
            i += 1
    
    return False



print('enter data of bst')
nums =  input().split(' ')

root = takeinput(nums)

target = 20
print('this is two sum or not', isTwoSum(root, target))

