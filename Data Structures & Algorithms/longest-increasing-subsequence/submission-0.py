class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [0] * n
        dp[0] = 0

        for i in range(n):
            j = i
            # find best LIS for numbers smaller than nums[i]
            best = 0
            while j >= 0:
                if nums[j] < nums[i]:
                    best = max(dp[j], best)
                j -= 1

            # its result is 1 + LIS for first number smaller than nums[i]
            dp[i] = best + 1
        
        return max(dp)
