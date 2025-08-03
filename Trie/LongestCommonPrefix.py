class TrieNode:
    def __init__(self, char):
        self.data = char
        self.children = [None]*26
        self.isTrimiinal = False
        self.childCount = 0

class Trie:
    def __init__(self, char):
        self.root = TrieNode(char)
    
    def insertUtil(self, root, word):
        # base case
        if len(word) == 0:
            root.children = True
            return 
        
        index = ord(word[0]) - ord('a')
        nextNode = None
        if root.children[index] != None:
            nextNode = root.children[index]
        else:
            nextNode = TrieNode(word[0])
            root.childCount += 1
            root.children[index] = nextNode
        
        # recursion call
        self.insertUtil(nextNode, word[1:])

    def insertWord(self, word):
        self.insertUtil(self.root, word)
    
    def lcp(self, root, firstString, ans):
        # base case
        if root.childCount == 0:
            return
        
        index = ord(firstString[0]) - ord('a')
        if root.childCount == 1:
            ans[0] += firstString[0]
        else:
            return 

        self.lcp(root.children[index], firstString[1:], ans)

    def findLCP(self, firstString, ans):
        self.lcp(self.root, firstString, ans)

# arr = ['bhawesh', 'bhavesh', 'bhavna', 'bhavya', 'bhanu', 'bhaghyashri']
# arr = ['coding', 'codezer', 'codeingning', 'coders']
arr = ['ninja', 'night', 'nil']

t = Trie(None)
for word in arr:
    t.insertWord(word)

firstString = arr[0]
ans = ['']
t.findLCP(firstString, ans)

print('longest common prefix', ans[0])