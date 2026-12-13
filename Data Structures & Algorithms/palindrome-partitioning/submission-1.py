class Solution:
    def partition(self, s: str) -> List[List[str]]:
        
        def isPalindrome(s):
            l, r = 0, len(s) - 1
            while l < r:
                if s[l] != s[r]:
                    return False
                l += 1
                r -= 1

            return True

        path, res = [s[0]], []
        # two options: add to latest string, start new one
        def backtrack(idx):
            # processed all characters
            if idx == len(s):
                for substring in path:
                    if not isPalindrome(substring):
                        return
                res.append(path[:])
                return

            # add to latest string
            path[-1] += s[idx]
            backtrack(idx + 1)
            path[-1] = path[-1][:-1]
            if not isPalindrome(path[-1]):
                return
            # start new substring in path
            path.append(s[idx])
            backtrack(idx + 1)
            path.pop()

        backtrack(1)

        return res



        