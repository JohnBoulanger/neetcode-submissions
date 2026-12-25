from collections import defaultdict, deque

class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        inDegree = defaultdict(int)
        adj = defaultdict(set)

        for word in words:
            for c in word:
                inDegree[c] = 0

        for i in range(len(words)):
            if i == len(words) - 1:
                continue

            word1, word2 = words[i], words[i+1]

            minLen = min(len(word1), len(word2))
            for j in range(minLen):
                ch1, ch2 = word1[j], word2[j]
                # share prefix but word1 is longer, so no words can be made
                if ch1 == ch2 and j == minLen - 1 and len(word1) > len(word2):
                    return ""
                # first letter differs, tells us ordering
                if ch1 != ch2:
                    if ch2 not in adj[ch1]:
                        adj[ch1].add(ch2)
                        inDegree[ch2] += 1
                    break

        # topological sort
        q = deque()
        n = 0
        for c in inDegree.keys():
            n += 1
            if inDegree[c] == 0:
                q.append(c)

        topoOrder = []

        while q:
            c = q.popleft()
            topoOrder.append(c)
            for nei in adj[c]:
                inDegree[nei] -= 1
                if inDegree[nei] == 0:
                    q.append(nei)

        if n != len(topoOrder):
            return ""

        return "".join(topoOrder)