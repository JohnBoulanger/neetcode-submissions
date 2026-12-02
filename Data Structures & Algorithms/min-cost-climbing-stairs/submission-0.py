class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        prev = cost[0]
        cur = cost[1]

        for i in range(2, len(cost)):
            # cost of stair i to next is the cheaper of the two previous + cost of stair i itself
            cheapest = min(prev, cur) + cost[i]
            prev, cur = cur, cheapest


        # return cheaper of last two stairs (1 jump or 2)
        return min(prev, cur)