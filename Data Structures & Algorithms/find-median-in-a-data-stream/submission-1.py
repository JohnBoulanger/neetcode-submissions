import heapq

class MedianFinder:

    def __init__(self):
        # max heap of smallest half of nums
        self.s = []
        # min heap of largest half of nums
        self.l = []

    def addNum(self, num: int) -> None:
        # always add num to max heap
        heapq.heappush(self.s, -num)
        # take largest from max heap, move to min heap
        largest = -heapq.heappop(self.s)
        heapq.heappush(self.l, largest)
        # if min heap has more values than max heap, move smallest val over to max heap
        if len(self.l) > len(self.s):
            smallest = heapq.heappop(self.l)
            heapq.heappush(self.s, -smallest)

    def findMedian(self) -> float:
        # odd amount, max heap always have more
        if len(self.l) < len(self.s):
            return -self.s[0]
        else:
            return (-self.s[0] + self.l[0]) / 2
        