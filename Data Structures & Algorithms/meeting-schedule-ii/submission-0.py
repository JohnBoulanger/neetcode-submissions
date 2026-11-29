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
        
        # no meetings, no rooms needed
        if not intervals: return 0
        # sort by start time
        intervals.sort(key=lambda x: x.start)
        rooms = 0

        # only track end time of meetings in heap
        meetingsInProgress = []
        heapq.heapify(meetingsInProgress)

        for interval in intervals:
            # remove all meetings that have finished at time interval.start
            while meetingsInProgress and interval.start >= meetingsInProgress[0]:
                heapq.heappop(meetingsInProgress)

            heapq.heappush(meetingsInProgress, interval.end)
            # however many meetings are in progress, thats how many rooms we need
            rooms = max(rooms, len(meetingsInProgress))

        return rooms
    