class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        colZero = set()
        rowZero = set()

        rows, cols = len(matrix), len(matrix[0])

        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == 0:
                    colZero.add(c)
                    rowZero.add(r)

        for r in range(rows):
            for c in range(cols):
                if r in rowZero or c in colZero:
                    matrix[r][c] = 0
                    
        return
        