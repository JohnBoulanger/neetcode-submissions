class Solution:
    def reverseBits(self, n: int) -> int:
        bits = []
        print(n)
        while n > 0:
            bits.append(str(n & 1))
            n = n >> 1

        while len(bits) < 32:
            bits.append("0")

        bits.reverse()
        res = 0
        for i in range(32):
            res += int(bits[i]) * (2**i)

        return res