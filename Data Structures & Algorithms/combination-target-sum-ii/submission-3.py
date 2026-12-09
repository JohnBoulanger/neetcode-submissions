class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res, path = [], []

        def backtrack(idx, total):
            if total == target:
                res.append(path[:])
                return

            if idx >= len(candidates) or total > target:
                return

            # take number
            path.append(candidates[idx])
            backtrack(idx + 1, total + candidates[idx])
            path.pop()
            # move to next available number
            while idx < len(candidates) - 1 and candidates[idx] == candidates[idx + 1]:
                idx += 1
            backtrack(idx + 1, total)

        backtrack(0, 0)
        return res