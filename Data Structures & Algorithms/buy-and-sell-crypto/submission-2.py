class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        best = 0
        minim = float("inf")
        for p in prices:
            minim = min(minim, p)
            best = max(best, p - minim)

        return best