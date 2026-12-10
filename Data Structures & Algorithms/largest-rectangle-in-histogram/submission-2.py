class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # monotonically increasing stack
        stack = []
        best = 0

        for i, h in enumerate(heights):
            # compute best area we can make with limiting height h
            l = i
            while stack and h <= stack[-1][0]:
                height, l = stack.pop()
                best = max(best, (i - l) * height)
            
            stack.append((h, l))

        # afterwards, see if any remaining heights beat best area since they can stretch to end
        for h, l in stack:
            best = max(best, (len(heights) - l) * h)

        return best
            