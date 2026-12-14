class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: x[1])

        curEnd = float("-inf")
        overlapping = 0

        for interval in intervals:
            if interval[0] < curEnd:
                overlapping += 1
            else:
                curEnd = interval[1]

        return overlapping