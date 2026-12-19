class Solution:
    def myPow(self, x: float, n: int) -> float:
        # switch to positive problem
        if n < 0:
            x, n = 1 / x, -n

        res = 1.0
        while n:
            if n % 2 == 1:   # odd: pull out one x
                res *= x
            x *= x           # square the base
            n //= 2          # halve the exponent (with floor)
        return res