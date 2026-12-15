class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        silly = 0
        for num in nums:
            silly = silly ^ num

        return silly