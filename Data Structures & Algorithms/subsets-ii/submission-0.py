class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        
        path, res = [], set()
        nums.sort()

        def backtrack(idx):
            if idx == len(nums):
                if tuple(path) not in res:
                    res.add(tuple(path[:]))
                return

            # include num[i]
            path.append(nums[idx])
            backtrack(idx + 1)
            # skip num[i]
            path.pop()
            backtrack(idx + 1)

        backtrack(0)
        return [list(r) for r in res]