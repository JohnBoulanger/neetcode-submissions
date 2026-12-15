class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        res = 0
        # a number ^ number == 0, so all bits will cancel for duplicates since they appear 2x in each bit
        # and only the single number will remain
        for num in nums:
            res = res ^ num

        return res