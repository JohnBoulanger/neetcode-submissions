class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        best = nums[0]
        smallest, largest = nums[0], nums[0]
        for i in range(1, len(nums)):
            options = (nums[i], nums[i] * largest, nums[i] * smallest)
            smallest = min(options)
            largest = max(options)
            best = max(best, largest)

        return best