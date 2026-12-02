import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        kLargest = []

        for num in nums:
            # replace existing kth largest or add if not holding k elements yet
            heapq.heappush(kLargest, num)

            if len(kLargest) > k:
                heapq.heappop(kLargest)

        return kLargest[0]