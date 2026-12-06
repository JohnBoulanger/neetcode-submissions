class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        

        path, res = [], []
        def backtrack(idx, total):
            # found combination where total = target
            if total == target:
                res.append(path[:])
                return
            
            # return if reached end or exceeded total
            if idx >= len(nums) or total > target:
                return

            path.append(nums[idx])
            # try same number
            backtrack(idx, total + nums[idx])
            # move on to next
            path.pop()
            backtrack(idx + 1, total)

        backtrack(0, 0)

        return res
        