"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
import heapq

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:

        # sort intervals by start time
        intervals.sort(key=lambda x: x.start)

        # min heap that stores the active meetings in progress at time h in
        # order of which they finish (end)
        h = []
        maxMeetings = 0

        for interval in intervals:
            # remove any meetings that have finished up to now (interval.start)
            while h and h[0] <= interval.start:
                heapq.heappop(h)

            # add the current meeting and see how many are still running
            heapq.heappush(h, interval.end)
            maxMeetings = max(maxMeetings, len(h))

        return maxMeetings

