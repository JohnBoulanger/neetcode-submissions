from collections import deque

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        
        def validSwap(a, b):
            misses = 0
            for ch1, ch2 in zip(a, b):
                if ch1 != ch2:
                    misses += 1
                if misses > 1:
                    return False

            return True

        def bfs(q):
            length = 1
            while(q):
                for _ in range(len(q)):
                    curWord = q.popleft()
                    if curWord == endWord:
                        return length
                    for word in wordSet:
                        if validSwap(curWord, word) and word not in visited:
                            q.append(word)
                            visited.add(word)

                length += 1
            return 0

        wordSet = set(wordList)
        visited = set()
        q = deque()
        visited.add(beginWord)
        q.append(beginWord)

        length = bfs(q)
        return length