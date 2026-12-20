class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        strToInt = {
            "0": 0,
            "1": 1,
            "2": 2,
            "3": 3,
            "4": 4,
            "5": 5,
            "6": 6,
            "7": 7,
            "8": 8,
            "9": 9
        }

        if "0" in [num1, num2]:
            return "0"

        digit1, digit2 = len(num1), len(num2)
        res, carry = [], 0
        num1, num2 = num1[::-1], num2[::-1]

        for i in range(len(num1)):
            if i > 0:
                res.append([0] * i)
            else:
                res.append([])
            carry = 0
            for j in range(len(num2)):
                mul = strToInt[num1[i]] * strToInt[num2[j]] + carry
                carry = mul // 10
                res[i].append(mul % 10)
            if carry != 0:
                res[i].append(carry)

        total, carry = [], 0
        longest = max(len(row) for row in res)

        for col in range(longest):
            s = carry
            for row in res:
                if col < len(row):
                    s += row[col]
            total.append(s % 10)
            carry = s // 10

        while carry:
            total.append(carry % 10)
            carry //= 10

        return "".join(str(d) for d in reversed(total))
        