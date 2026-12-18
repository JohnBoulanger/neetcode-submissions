from collections import defaultdict

class TimeMap:

    def __init__(self):
        self.store = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append((value, timestamp))
        

    def get(self, key: str, timestamp: int) -> str:
        if not self.store[key] or self.store[key][0][1] > timestamp:
            return ""
        l, r = 0, len(self.store[key]) - 1
        while l < r:
            mid = (r + l + 1) // 2
            if self.store[key][mid][1] == timestamp:
                return self.store[key][mid][0]
            elif self.store[key][mid][1] > timestamp:
                r = mid - 1
            else:
                l = mid

        return self.store[key][l][0]
