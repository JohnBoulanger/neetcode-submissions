class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)

        def eatInTime(rate):
            t = 0
            for p in piles:
                t += (p + rate - 1) // rate

            return t <= h

        while l < r:
            rate = (r + l) // 2
            if eatInTime(rate):
                r = rate
            else:
                l = rate + 1

        return l
