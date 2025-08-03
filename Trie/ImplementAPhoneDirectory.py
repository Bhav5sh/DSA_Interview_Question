class TrieNode:
    def __init__(self, char):
        self.data = char
        self.children = [None]*26
        self.isTriminal = False

class Trie:
    def __init__(self, char):
        self.root = TrieNode(char)

    def insertUtil(self, root, word):
        # base case
        if len(word) == 0:
            root.isTriminal = True
            return
        
        index = ord(word[0]) - ord('a')
        nextNode = None
        if root.children[index] != None:
            nextNode = root.children[index]
        else:
            nextNode = TrieNode(word[0])
            root.children[index] = nextNode 
        
        # recursion call
        self.insertUtil(nextNode, word[1:])

    def insertWord(self, word):
        self.insertUtil(self.root, word)
    
    def printSuggestion(self, curr, prefixStr, temp):
        if curr.isTriminal == True:
            temp.append(prefixStr)

        for charassci in range(ord('a'), ord('z') + 1):
            childNode = curr.children[charassci - ord('a')]
            if childNode != None:
                self.printSuggestion(childNode, prefixStr + chr(charassci), temp)
            
    def solve(self, root, prefix, ans):
        prev = root
        prefixStr = ''
        # print('prefixout', prefix)
        for lastchar in prefix:
            # print('last', lastchar)
            index = ord(lastchar) - ord('a')
            curr = prev.children[index]
            # print('prefix', prefixStr)
            temp = []
            if curr != None:    # last letter found 
                prefixStr += lastchar
                self.printSuggestion(curr, prefixStr, temp)
                ans.append(temp)

                prev = curr
    def phoneDirectory(self, prefix, ans):
        self.solve(self.root, prefix, ans)

t = Trie(None)
arr = ['cod', 'coding', 'codding', 'code', 'coly']
for string in arr:
    t.insertWord(string)

prefix = 'coding'
ans = []
t.phoneDirectory(prefix, ans)

print(f'print all suggestion of prefix {prefix}', ans)

# for last in prefix:
#     print(last, end=' ')