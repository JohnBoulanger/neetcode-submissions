from collections import defaultdict

class TrieNode:
    def __init__(self):
        self.children = defaultdict(TrieNode)
        self.endOfWord = False

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()
        # populate trie with words
        def populate(node, word):
            for c in word:
                node = node.children[c]
            node.endOfWord = True

        for word in words:
            populate(root, word)

        def inRange(r, c):
            if r < 0 or c < 0 or r >= rows or c >= cols:
                return False
            return True

        def dfs(r, c, visited, node, path):
            visited.add((r,c))
            directions = ((1,0), (0,1), (-1,0), (0,-1))
            if node.endOfWord:
                res.add(path)
                node.endOfWord = False
                
            for d in directions:
                nr, nc = r + d[0], c + d[1]
                # given current trie path, if neighbor is child of current trie node, keep going
                if inRange(nr, nc) and (nr, nc) not in visited and board[nr][nc] in node.children:
                    char = board[nr][nc]

                    # keep searching
                    dfs(nr, nc, visited, node.children[char], path + char)
            # backtrack
            visited.discard((r,c))

        visited = set()
        res = set()
        rows, cols = len(board), len(board[0])
        for r in range(rows):
            for c in range(cols):
                if board[r][c] in root.children:
                    path = board[r][c]
                    dfs(r, c, visited, root.children[board[r][c]], path)

        return list(res)