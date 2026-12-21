from collections import defaultdict

class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        reachable = defaultdict(int)
        reachable[nums[0]] += 1
        reachable[-nums[0]] += 1

        for i in range(1, len(nums)):
            nextReach = defaultdict(int)
            for reached in reachable.keys():
                nextReach[reached + nums[i]] += reachable[reached]
                nextReach[reached - nums[i]] += reachable[reached]

            reachable = nextReach
        
        return reachable[target]
        

