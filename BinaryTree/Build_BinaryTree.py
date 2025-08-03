#  1 3 7 -1 -1 11 -1 -1 5 17 -1 -1 -1

from collections import deque

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

# using recurrsion
def BuildTree(root):
    print('Enter data for node')
    data = int(input())
    root = Node(data)

    if data == -1:
        return None

    print('Insert data in left of node', data)
    root.left = BuildTree(root.left)

    print('Insert data in right of node', data)
    root.right = BuildTree(root.right)

    return root

# level order traversal
def LevelOredrTraversal(root):
    q = deque()
    q.append(root)
    q.append(None)

    while q:
        size = len(q)

        for i in range(size):
            node = q.popleft()

            if node == None:  # old level is complete and now start the next level 
                print()
                if len(q) != 0:
                    q.append(None)
            else:  # still in current level
                print(node.data, end=' ')
                if node.left:
                    q.append(node.left)
                    
                if node.right:
                    q.append(node.right)


def Inorder_Traversal(root):
    #  base case
    if root == None:
        return
    
    # L
    Inorder_Traversal(root.left)
    # N
    print(root.data, end=' ')
    # R
    Inorder_Traversal(root.right)

def preOrder_Traversal(root):
    # base case
    if root == None:
        return 

    # N
    print(root.data, end=' ')
    # L
    preOrder_Traversal(root.left)
    # R
    preOrder_Traversal(root.right)


def postOredr_Traversal(root):
    # base case
    if root == None:
        return
    
    # L
    postOredr_Traversal(root.left)
    # R
    postOredr_Traversal(root.right)
    # N
    print(root.data, end=' ')

# build binary tree using level order traversal
def CreateTreeFromLeveOrderTraversal(root):
    q = deque()
    print('Enter Root node')
    data = int(input())
    if data != -1:
        root = Node(data)
        q.append(root)

    while q:
        temp = q.popleft()

        print('Enter left data of node', temp.data)
        data = int(input())
        newNode = Node(data)
        if data == -1:
            temp.left = None
        else:
            temp.left = newNode
            q.append(newNode)

        print('Enter right data of node', temp.data)
        data = int(input())
        newNode = Node(data)
        if data == -1:
            temp.right = None
        else:
            temp.right = newNode
            q.append(newNode)
        
    return root

root = None
# root = BuildTree(root)
root =  CreateTreeFromLeveOrderTraversal(root)

print('print element of level order trversal\n')
LevelOredrTraversal(root)

print('\nInoder Traversal')
Inorder_Traversal(root)

print('\npreoredrTraversal\n')
preOrder_Traversal(root)

print('\n Postorder Traversal\n')
postOredr_Traversal(root)
