from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = deque()
        res = []
        for i in range(k):
            # remove numbers smaller that are already in q, no point in holding them
            while q and q[-1][0] < nums[i]:
                q.pop()
            # add number to end of q
            q.append((nums[i], i))

        res.append(q[0][0])
        # slide, update q, update res
        for i in range(k, len(nums)):
            # remove any old items in the queue less than new num
            while q and q[-1][0] < nums[i]:
                q.pop()
            # add new num to end of queue
            q.append((nums[i], i))
            # remove any of our largest values in the q that are not in the window anymore
            while q and q[0][1] <= i - k:
                q.popleft()

            # add largest valid value
            res.append(q[0][0])

        return res