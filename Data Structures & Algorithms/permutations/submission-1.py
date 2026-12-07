class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        res, path = [], []
        taken = [False for _ in range(len(nums))]

        def backtrack():
            if len(path) == len(nums):
                res.append(path[:])
                return

            # remember the numbers that have been used from previous iteration
            for i in range(len(nums)):
                if not taken[i]:
                    path.append(nums[i])
                    taken[i] = True
                    backtrack()
                    path.pop()
                    taken[i] = False

        backtrack()
        return res