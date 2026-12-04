import heapq

class MedianFinder:

    def __init__(self):
        self.small = []
        self.large = []

    def addNum(self, num: int) -> None:
        heapq.heappush(self.small, -num)
        largestInSmall = -heapq.heappop(self.small)
        heapq.heappush(self.large, largestInSmall)
        if len(self.large) > len(self.small):
            smallestInLarge = heapq.heappop(self.large)
            heapq.heappush(self.small, -smallestInLarge)

        

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return -self.small[0]
        else:
            return (-self.small[0] + self.large[0]) / 2



        