from collections import Counter, defaultdict

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # grow the window until we have all characters counts in the substring, shrink it until it becomes invalid, store the smallest one we find

        if len(t) > len(s): return ""

        l, r = 0, 0

        countT = Counter(t)
        countS = defaultdict(int)

        have, need = 0, len(countT)

        res = ""

        while r < len(s):
            # grow window
            countS[s[r]] += 1
            # check if newly added character helps meet a target in t
            if countS[s[r]] == countT[s[r]]:
                have += 1

            # if we have everything we need in the window, shrink it and save the smallest
            # substring that is still valid
            while have == need:
                # save best if new smallest
                if not res or (r - l + 1) < len(res):
                    res = s[l:r+1]

                # shrink window
                countS[s[l]] -= 1
                if countS[s[l]] < countT[s[l]]:
                    have -= 1
                l += 1

            r += 1

        return res