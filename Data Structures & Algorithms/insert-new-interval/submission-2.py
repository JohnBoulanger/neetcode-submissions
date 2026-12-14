class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:

        intervals.sort(key=lambda x: x[1])

        res, idx = [], 0
        while idx < len(intervals) and newInterval[0] > intervals[idx][1]:
            res.append(intervals[idx])
            idx += 1

        # merge intervals overlapping with newInterval
        minStart, maxEnd = newInterval[0], newInterval[1]
        while idx < len(intervals) and maxEnd >= intervals[idx][0]: 
            minStart = min(intervals[idx][0], minStart)
            maxEnd = max(intervals[idx][1], maxEnd)
            idx += 1

        res.append([minStart, maxEnd])
        res.extend(intervals[idx:len(intervals)])
        return res