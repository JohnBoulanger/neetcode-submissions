from collections import Counter
class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        reachable = Counter()
        reachable[nums[0]] += 1
        reachable[-nums[0]] += 1

        for i in range(1, len(nums)):
            new = Counter()
            for reached in reachable.keys():
                new[reached + nums[i]] += reachable[reached]
                new[reached - nums[i]] += reachable[reached]
            reachable = new

        return reachable[target]