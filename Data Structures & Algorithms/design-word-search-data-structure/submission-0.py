from collections import defaultdict

class TrieNode:

    def __init__(self):
        self.children = defaultdict(TrieNode)
        self.endOfWord = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        node = self.root
        for c in word:
            node = node.children[c]
        node.endOfWord = True
        
    def search(self, word: str) -> bool:
        
        def dfs(i, node):
            # reached end of word (base case)
            if i == len(word):
                return node.endOfWord
            # check all childrens paths if "."
            c = word[i]
            if c == ".":
                for child in node.children.values():
                    if dfs(i + 1, child):
                        return True
                return False
            # otherwise search down tree normally, return early if chlid doesnt exist
            else:
                if c not in node.children:
                    return False

            return dfs(i + 1, node.children[c])

        return dfs(0, self.root)

                    

