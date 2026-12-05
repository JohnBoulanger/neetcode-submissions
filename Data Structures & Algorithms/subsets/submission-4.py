class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:

        path, res = [], []
        def backtrack(start):
            # made choices on all n numbers
            if start == len(nums):
                res.append(path[:])
                return
            # path take num i
            path.append(nums[start])
            backtrack(start + 1)
            # path dont take num i
            path.pop()
            backtrack(start + 1)
            return

        backtrack(0)

        return res