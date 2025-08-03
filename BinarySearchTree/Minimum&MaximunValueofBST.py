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


def takeInput(nums):
    root = None
    for num in nums:
        root = insertion(root, int(num))
    
    return root

def Search(root, element):
    # base case
    if root == None:
        return None

    if root.data == element:
        return root
    
    if root.data > element:
        return Search(root.left, element)
    else:
        return Search(root.right, element)
    

def minValue(root):
    temp = root
    while temp.left != None:
        temp = temp.left
    
    return temp

def maxValue(root):
    temp = root
    while temp.right != None:
        temp = temp.right

    return temp

def InorderPredecessor(root, element):
    elementNode = Search(root, element)
    maxValueFromLeftSubTree = maxValue(elementNode.left)

    return maxValueFromLeftSubTree.data

def InorederSuccessor(root, element):
    elementNode = Search(root, element)
    minValueFromRightSubtree = minValue(elementNode.right)

    return minValueFromRightSubtree.data


print('enter data of bst')
nums = input().split(' ')
root = takeInput(nums)

print()
mini = minValue(root)
print('minimum element of bst', mini.data)
print()
maxi = maxValue(root)
print('maximum element of bst', maxi.data)
print()
print('inoredr predecessor of node 50', InorderPredecessor(root, 50))
print()
print('inoredr successor of node 50', InorederSuccessor(root, 50))