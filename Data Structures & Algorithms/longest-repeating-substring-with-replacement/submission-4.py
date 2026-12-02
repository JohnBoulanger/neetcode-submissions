from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        cnt = defaultdict(int)

        best = 0
        l, r = 0, 0

        while r < len(s):
            # grow window
            cnt[s[r]] += 1
            mostFreq = max(cnt.values())
            # shrink window while invalid
            while ((r - l + 1) - mostFreq) > k:
                cnt[s[l]] -= 1
                if cnt[s[l]] == 0:
                    del cnt[s[l]]

                l += 1
                mostFreq = max(cnt.values())

            best = max(best, (r - l + 1))
            r += 1

        return best
                
        