class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)

        smallest, largest = nums[0], nums[0]
        res = largest

        for i in range(1, n):
            options = (nums[i], largest * nums[i], smallest * nums[i])
            largest = max(options)
            smallest = min(options)
            res = max(res, largest)

        return res