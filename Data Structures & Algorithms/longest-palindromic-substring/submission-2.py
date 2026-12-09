class Solution:
    def longestPalindrome(self, s: str) -> str:

        def expandAroundCenter(idx):
            c = s[idx]
            l, r = idx, idx

            # expand l and r while same as start
            while l > 0 and s[l - 1] == c:
                l -= 1
            while r < len(s) - 1 and s[r + 1] == c:
                r += 1

            # expand l and r while same as eachother
            while l > 0 and r < len(s) - 1 and s[l - 1] == s[r + 1]:
                l -= 1
                r += 1

            return (l, r)


        best = [0,0]
        for i in range(len(s)):
            l, r = expandAroundCenter(i)
            if (r - l) > best[1] - best[0]:
                best[0], best[1] = l, r

        return s[best[0] : best[1] + 1]