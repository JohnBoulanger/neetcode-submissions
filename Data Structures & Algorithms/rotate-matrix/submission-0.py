class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        # (r,c) --> (c, n-1-r)

        for r in range(n // 2):
            for c in range(r, n-r-1):
                curRow, curCol = r, c
                prev = matrix[curRow][curCol]
                for i in range(4):
                    nxt = matrix[curCol][n-1-curRow]
                    matrix[curCol][n-1-curRow] = prev
                    curRow, curCol = curCol, n-1-curRow
                    prev = nxt
        return