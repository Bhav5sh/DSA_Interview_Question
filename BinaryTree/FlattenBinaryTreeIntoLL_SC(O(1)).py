class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
    
def buildtree(root):
    print('enter data of node')
    data = int(input())
    root = Node(data)

    if data == -1:
        return None
    
    print('insert left data of node', data)
    root.left = buildtree(root.left)
    print('insert right data of node', data)
    root.right = buildtree(root.right)

    return root

# morris tarversal
def flattenIntoLinkedList(root):
    curr = root

    while curr != None:
        
        # current node ka left exist 
        if curr.left != None:
            predecessor =  curr.left

            while predecessor.right != None:
                predecessor = predecessor.right
            
            predecessor.right = curr.right
            curr.right = curr.left
            curr.left = None
        
        curr = curr.right


def PrintLinkedList(head):
    temp = head

    while temp != None:
        print(temp.data, end=' ')
        temp = temp.right


root = None
root = buildtree(root)

flattenIntoLinkedList(root)

PrintLinkedList(root)