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
        # step thru trie to end of word
        for c in word:
            node = node.children[c]

        node.endOfWord = True        

    def search(self, word: str) -> bool:
        
        def dfs(idx, node):
            # base case
            if idx == len(word):
                return node.endOfWord

            # try all children if "."
            if word[idx] == ".":
                for child in node.children.values():
                    if dfs(idx + 1, child):
                        return True
                return False

            # keep moving if not
            if word[idx] not in node.children:
                return False
            return dfs(idx + 1, node.children[word[idx]])

        return dfs(0, self.root)