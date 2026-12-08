class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        
        path, res = [], []
        nums.sort()

        def backtrack(idx):
            if idx == len(nums):
                res.append(path[:])
                return

            # include num[i]
            path.append(nums[idx])
            backtrack(idx + 1)
            path.pop()
            # skip till next new num
            while idx + 1 < len(nums) and nums[idx] == nums[idx + 1]:
                idx += 1
            backtrack(idx + 1)

        backtrack(0)
        return res