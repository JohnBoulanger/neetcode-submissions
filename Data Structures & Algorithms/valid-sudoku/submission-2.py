class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rowSets = [set() for _ in range(9)]
        colSets = [set() for _ in range(9)]
        gridSets = [set() for _ in range(9)]
        
        for r in range(len(board)):
            for c in range(len(board[0])):
                val = board[r][c]
                if val == ".": continue
                if val not in rowSets[r] and val not in colSets[c] and val not in gridSets[(r // 3) * 3 + (c // 3)]:
                    rowSets[r].add(val)
                    colSets[c].add(val)
                    gridSets[(r // 3) * 3 + (c // 3)].add(val)
                else:
                    return False

        return True