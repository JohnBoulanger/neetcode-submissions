class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: x[1])

        res, curEnd = 0, float('-inf')

        for interval in intervals:
            if interval[0] < curEnd:
                res += 1
            else:
                curEnd = interval[1]

        return res        

        