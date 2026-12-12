class Solution:
    def search(self, nums: List[int], target: int) -> int:

        def search(l, r):
            while l <= r:
                mid = (r + l) // 2
                if nums[mid] == target:
                    return mid
                elif nums[mid] < target:
                    l = mid + 1
                else:
                    r = mid - 1
                
            return -1

        # first bin search, find minimum
        l, r = 0, len(nums) - 1

        while l < r:
            mid = (r + l) // 2
            # increasing, search right
            if nums[mid] < nums[r]:
                r = mid
            # mid larger than r, min in between
            elif nums[mid] > nums[r]:
                l = mid + 1

        # l holds min idx, bin search on left half and right half for exact
        minIdx = l
        leftSearch = search(minIdx, len(nums) - 1)
        rightSearch = search(0, minIdx)


        if leftSearch != -1:
            return leftSearch
        elif rightSearch != -1:
            return rightSearch
        return -1

        