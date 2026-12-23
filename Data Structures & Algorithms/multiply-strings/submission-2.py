class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        
        if num1 == "0" or num2 == "0": return "0"

        rows = []

        num1, num2 = num1[::-1], num2[::-1]

        for i in range(len(num1)):
            carry = 0
            rows.append([0] * i)
            for j in range(len(num2)):
                num = int(num1[i]) * int(num2[j]) + carry
                rows[i].append(num % 10)
                carry = num // 10

            if carry:
                rows[i].append(carry)

        cols = max(len(row) for row in rows)
        res = []
        carry = 0
        for i in range(cols):
            num = 0
            for row in rows:
                if i < len(row):
                    num += row[i]
            val = num + carry
            res.append(str(val % 10))
            carry = val // 10

        while carry:
            res.append(str(carry % 10))
            carry //= 10 

        res.reverse()

        return "".join(res)
                