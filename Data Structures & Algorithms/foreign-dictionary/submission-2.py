from collections import defaultdict, deque

class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        
        adj = defaultdict(list)
        inDegree = defaultdict(int)

        # populate inDegree dict with characters
        for word in words:
            for c in word:
                inDegree[c] = 0

        chars = len(inDegree)

        # build character dependency graph
        for i in range(len(words) - 1):
            w1 = words[i]
            w2 = words[i+1]
            n = min(len(w1), len(w2))
            
            for j in range(n):
                # word1 is longer than word2 and share same prefix, no word can be made
                if j == len(w2)-1 and w1[j] == w2[j] and len(w1) > len(w2):
                    return ""

                # first character mismatch:
                if w1[j] != w2[j]:
                    # edge doesnt exist yet, add it
                    if w2[j] not in adj[w1[j]]:
                        # char w1[j] preceeds w2[j]
                        adj[w1[j]].append(w2[j])
                        inDegree[w2[j]] += 1
                    break

        # khans algorithm
        topoOrder = []
        q = deque(c for c, v in inDegree.items() if v == 0)
        while q:
            c = q.popleft()
            topoOrder.append(c)
            for nei in adj[c]:
                inDegree[nei] -= 1
                if inDegree[nei] == 0:
                    q.append(nei)

        return "" if chars != len(topoOrder) else "".join(topoOrder)