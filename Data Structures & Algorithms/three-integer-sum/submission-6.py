class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # sort nums in place
        nums.sort()
        res = []
        i = 0
        for i in range(len(nums)):
            # skip duplicate starts
            if i > 0 and nums[i] == nums[i-1]:
                i += 1
                continue
            
            l, r = i + 1, len(nums) - 1
            # two pointer approach where target = -nums[i]
            target = -nums[i]
            while l < r:
                if nums[l] + nums[r] > target:
                    r -= 1
                elif nums[l] + nums[r] < target:
                    l += 1
                else:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1
                    # find new starting number for l to avoid triplet duplicates
                    while l < len(nums) and nums[l] == nums[l-1]:
                        l += 1
                        
        return res