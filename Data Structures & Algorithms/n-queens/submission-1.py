class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        directions = ((1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1))

        def inRange(r, c):
            if r < 0 or c < 0 or r >= n or c >= n:
                return False
            return True

        def validQueen(r, c):
            for d in directions:
                dr, dc = 0, 0
                # scan direction until OB, Q == Queen
                while inRange(r + dr, c + dc):
                    if board[r + dr][c + dc] == "Q":
                        return False
                    dr += d[0]
                    dc += d[1]
            return True

        def buildSolution():
            res = []
            for row in board:
                res.append("".join(row))

            return res

        board = [["."] * n for _ in range(n)]
        res = []
        used = set()

        def backtrack(row, queens):
            if queens == n:
                res.append(buildSolution())
                return

            for col in range(n):
                if col not in used and validQueen(row, col):
                    board[row][col] = "Q"
                    used.add(col)
                    backtrack(row + 1, queens + 1)
                    board[row][col] = "."
                    used.discard(col)

        backtrack(0, 0)

        return res
