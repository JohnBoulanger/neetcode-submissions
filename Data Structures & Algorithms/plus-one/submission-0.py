class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        power = len(digits)-1
        num = 0
        for i in range(len(digits)):
            num += digits[i] * (10**power)
            power -= 1

        num += 1
        res = []
        while num != 0:
            res.append(num % 10)
            num = num // 10

        res.reverse()
        return res
