from collections import defaultdict

class TrieNode:

    def __init__(self):
        self.children = defaultdict(TrieNode)
        self.endOfWord = False

class PrefixTree:

    # the root defines the empty prefix
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for c in word:
            # walk down trie, missing node is created if c not in children
            node = node.children[c]

        # current node we are on is the end of an inserted word
        node.endOfWord = True

    def search(self, word: str) -> bool:
        node = self.root
        for c in word:
            # walk down trie 
            if c in node.children:
                node = node.children[c]
            # path is not contained in trie
            else:
                return False

        return node.endOfWord    

    def startsWith(self, prefix: str) -> bool:
        node = self.root
        for c in prefix:
            # walk down trie 
            if c in node.children:
                node = node.children[c]
            else:
                return False

        return True
        