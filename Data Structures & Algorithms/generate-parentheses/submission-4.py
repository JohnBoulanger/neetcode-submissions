class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        res = []

        def backtrack(path, left, right):
            if len(path) == n * 2:
                res.append(path[:])
                return

            # able to add left bracket and try that path
            if left < n:
                backtrack(path + "(", left + 1, right)
            # able to add right bracket and try that path
            if right < left:
                backtrack(path + ")", left, right + 1)

            return

        backtrack("", 0, 0)
        return res