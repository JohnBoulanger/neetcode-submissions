class Solution:
    def countSubstrings(self, s: str) -> int:
        
        def expandCenter(l, r):
            total = 0
            while l >= 0 and r < len(s) and s[l] == s[r]:
                total += 1
                l -= 1
                r += 1
            
            return total

        palindromes = 0
        for i in range(len(s)):
            palindromes += (expandCenter(i, i) + expandCenter(i-1, i))

        return palindromes