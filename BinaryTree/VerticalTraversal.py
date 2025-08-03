from collections import deque, defaultdict

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def buildTree(root):
    print('enter data of node')
    data = int(input())
    root = Node(data)

    if data == -1:
        return None
    
    print('insert left data of node', data)
    root.left = buildTree(root.left)
    print('insert right data of node', data)
    root.right = buildTree(root.right)

    return root

# level order traversal
def verticalTraversal(root, hd, level, ans):
    q = deque()
    q.append((root, (hd, level)))     # (node, (horizontal_Distance, level))
    HdToLevelwiseNodes = {}           # map(horizontaldistance, map(level, [list of the node]))

    while q:
        node, hdlvlpair = q.popleft()
        hd = hdlvlpair[0]
        level = hdlvlpair[1]

        if hd not in HdToLevelwiseNodes:
            HdToLevelwiseNodes[hd] = defaultdict(list) 

        HdToLevelwiseNodes[hd][level].append(node.data)

        if node.left:
            q.append((node.left, (hd - 1, level + 1)))

        if node.right:
            q.append((node.right, (hd + 1, level + 1)))

    print(HdToLevelwiseNodes)
    sorted_HdToLevelwiseNode = {}

    for hd, LevelWiseNode in sorted(HdToLevelwiseNodes.items()):
        sorted_HdToLevelwiseNode[hd] = LevelWiseNode

    for i in sorted_HdToLevelwiseNode.items():     # i --> (hd, levelwisemap)
        for j in i[1].items():     # j -- > (level, [nodes])
            for num in j[1]:       # num --> [nodes]
                ans.append(num)

    return ans


root = None
root = buildTree(root)

hd = 0
level = 0
ans = []
print('vertical traversal of tree', verticalTraversal(root, hd, level, ans))


# a =  {}
# data = int(input('enter'))
# hd = 0
# level = 0

# while data != -1:
#     if hd not in a:
#         a[hd] = defaultdict(list) 
    
#     a[hd][level].append(data)
        
    
#     data =  int(input('new val'))
#     hd = int(input('hd'))
#     level = int(input('level'))

# print(a)