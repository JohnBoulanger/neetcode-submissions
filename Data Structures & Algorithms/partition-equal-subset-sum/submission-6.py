class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        # cant be split equally in two
        if sum(nums) % 2 != 0:
            return False
        
        # set of all possible sums we can reach
        reachable = set()
        # target sum we need to be able to reach
        target = sum(nums) // 2

        for num in nums:
            next_reach = set()
            next_reach.add(num)
            # figure out how many new numbers we can reach with num
            for reached in reachable:
                next_reach.add(reached + num)

            # add to reachable set
            reachable |= next_reach
            if target in reachable:
                return True

        return False
            