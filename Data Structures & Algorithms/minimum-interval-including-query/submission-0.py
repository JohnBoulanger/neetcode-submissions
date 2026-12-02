import heapq

class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals.sort(key=lambda x: x[0])
        sortedQueries = sorted(queries)
        # i is current interval, ans is map from q to best, and h is minHeap sorted by interval length
        i, ans, h = 0, {}, []

        for q in sortedQueries:
            # add any intervals that start before q
            while i < len(intervals) and intervals[i][0] <= q:
                start, end = intervals[i]
                heapq.heappush(h, (end - start + 1, end))
                i += 1

            # remove any intervals that end before the query
            while h and h[0][1] < q:
                heapq.heappop(h)

            # since min-heap, take smallest interval that falls within the range of q
            if h:
                ans[q] = h[0][0]
            else:
                ans[q] = -1

        return [ans[q] for q in queries]
            