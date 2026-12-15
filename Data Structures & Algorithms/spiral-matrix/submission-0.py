class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        
        m = len(matrix)
        n = len(matrix[0])
        res, i, j, level = [], 0, -1, 0
        # goes m across, n-1 down, m-1 across, n-2 up, m-2 across, n-3 down...
        sign = 1
        while len(res) < (m*n):
            # right/left
            print(level)
            for _ in range(n - level):
                j += (1 * sign)
                res.append(matrix[i][j])
                
            level += 1
            # down/up
            for _ in range(m - level):
                i += (1 * sign)
                res.append(matrix[i][j])
                
            sign *= -1

        return res