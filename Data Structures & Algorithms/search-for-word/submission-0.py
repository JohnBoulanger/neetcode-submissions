class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        rows = len(board)
        cols = len(board[0])

        def inRange(r, c):
            if r < 0 or c < 0 or r >= rows or c >= cols:
                return False
            return True

        def dfs(r, c, visited, idx):
            visited.add((r, c))
            directions = ((1,0), (0,1), (-1,0), (0,-1))
            for d in directions:
                nr, nc = r + d[0], c + d[1]
                # only add to q if matches with next character needed and not already visited
                if inRange(nr, nc) and (nr, nc) not in visited and board[nr][nc] == word[idx]:
                    # completed word search, return early
                    if idx == len(word) - 1:
                        return True
                    if dfs(nr, nc, visited, idx + 1):
                        return True
            # backtrack
            visited.discard((r,c))
            return False

        visited = set()
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == word[0] and len(word) == 1 or board[r][c] == word[0] and dfs(r, c, visited, 1):
                    return True

        return False