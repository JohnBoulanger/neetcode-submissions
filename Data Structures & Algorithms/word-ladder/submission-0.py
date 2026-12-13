from collections import deque

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        wordSet = set(wordList)
        if endWord not in wordSet:
            return 0

        def validSwap(curWord, nextWord):
            misses = 0
            # if more than two chars differ, invalid swap
            for ch1, ch2 in zip(curWord, nextWord):
                if ch1 != ch2:
                    misses += 1
                if misses > 1:
                    return False
            return True

        def bfs(word):
            q = deque([word])
            used = set()
            used.add(word)
            iterations = 2
            while q:
                for _ in range(len(q)):
                    curWord = q.popleft()
                    if curWord == endWord:
                        return iterations
                    for nextWord in wordSet:
                        if validSwap(curWord, nextWord) and nextWord not in used:
                            q.append(nextWord)
                            used.add(nextWord)

                iterations += 1

            return float("inf")

        best = float("inf")
        for word in wordSet:
            if validSwap(beginWord, word):
                best = min(bfs(word), best)

        return best if best != float("inf") else 0