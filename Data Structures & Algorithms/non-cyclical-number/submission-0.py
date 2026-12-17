class Solution:
    def isHappy(self, n: int) -> bool:
        
        digits = []
        seen = set()
        seen.add(n)

        while n != 1: 
            # extract digits
            while n != 0:
                digits.append(n % 10)
                n = n // 10

            n = 0
            # square each digit and sum them
            for digit in digits:
                n += digit**2
            digits = []
            if n in seen:
                return False
            seen.add(n)

        return True

        
        