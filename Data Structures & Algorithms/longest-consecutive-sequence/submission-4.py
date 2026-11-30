from collections import defaultdict

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        best = 0

        for num in numSet:
            # start of new sequence
            if (num - 1) not in numSet:
                current = 0
                # see how far it goes
                while (num + current in numSet):
                    current += 1

                best = max(current, best)
        
        return best