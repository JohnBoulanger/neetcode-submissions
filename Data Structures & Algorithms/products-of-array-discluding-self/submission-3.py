class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        # product of everything left of nums[i]
        prefixProd = [1]
        # product of everything right of nums[i]
        suffixProd = [1]

        prod = 1
        for i in range(len(nums) - 1):
            prod *= nums[i]
            prefixProd.append(prod)

        prod = 1
        for i in range(len(nums) - 1, 0, -1):
            prod *= nums[i]
            suffixProd.append(prod)

        suffixProd.reverse()

        return [pre * suf for pre, suf in zip(prefixProd, suffixProd)]
        