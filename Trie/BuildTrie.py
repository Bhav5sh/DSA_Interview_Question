class TrieNode:
    def __init__(self, char):
        self.data = char
        self.Children = [None]*26
        self.isTriminal = False

class Trie:
    def __init__(self, char):
        self.root = TrieNode(char)  # root node creation 
    
    def insertUtil(self, root, word):
        # base case
        if len(word) == 0:
            root.isTriminal = True
            return
        
        index = ord(word[0]) - ord('a')
        nextNode = None

        if root.Children[index]  != None:   # char exist
            nextNode = root.Children[index]
        else: # char does not exist
            nextNode = TrieNode(word[0])    # create new node for first letter
            root.Children[index] = nextNode
        
        # recursive call
        self.insertUtil(nextNode, word[1:])

    def insertWord(self, word):
        self.insertUtil(self.root, word)

    def searchUtil(self, root, word):
        # base case
        if len(word) == 0:
            return root.isTriminal
        
        index = ord(word[0]) - ord('a')

        nextNode = None
        if root.Children[index] != None:    # char exist
            nextNode = root.Children[index]
        else:   # char does not exits
            return False
        
        # recursive call
        return self.searchUtil(nextNode, word[1:])

    def searchWord(self, word):
        return self.searchUtil(self.root, word)

    def delteUtil(self, root, word):
        # base case
        if len(word) == 0:
            if root.isTriminal:
                root.istriminal = False
                return True
            else:
                return False
        
        index = ord(word[0]) - ord('a')
        nextNode = None
        if root.Children[index] != None:
            nextNode = root.Children[index]
        else:
            return False
        
        # recursive call
        return self.delteUtil(nextNode, word[1:])

    def deleteWord(self, word):
        return self.delteUtil(self.root, word)

t = Trie(None)
t.insertWord('arm')
t.insertWord('do')
t.insertWord('timer')

if t.searchWord('timer'):
    print('word found')
else:
    print('word not found')


if t.deleteWord('arm'):
    print('successfully delete word')
else:
    print("word does not in trie, so we can't delete")